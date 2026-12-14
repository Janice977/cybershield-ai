"""Evaluate contextual anomaly labels without changing the reference model.

Run from the repository root with python -m src.anomaly_evaluation.
Synthetic context labels are not attack labels or a feature-rarity benchmark.
"""

import argparse
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import platform
import re
import tempfile

import numpy as np
from sklearn.metrics import average_precision_score, roc_auc_score

from src import anomaly
from src.engine import detect, normalize
from src.version import VERSION


DATASET = Path('data/anomaly_evaluation_v1.0.0.json')
OUTPUT = Path('reports/anomaly_evaluation_v1.0.0.json')
FROZEN_SHA256 = 'f010aff653f4506b0d07acea5ad4878f353c93b4013ace813361f04bb9d67bc1'
PARAMETERS = {'window_minutes': 10, 'fail_threshold': 5, 'spray_accounts': 4}
RULE_COUNTS = {'CSAI-001': 20, 'CSAI-002': 20, 'CSAI-003': 30, 'CSAI-004': 30}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def text_field(value):
    return isinstance(value, str) and bool(value.strip())


def reconstruct_alert(case):
    """Reproduce the target alert from its documented synthetic event recipe."""
    cid = case['case_id']
    rule = case['rule_id']
    recipe = case.get('event_recipe')
    require(isinstance(recipe, dict), f'{cid}: invalid event_recipe')
    count = recipe.get('event_count')
    require(type(count) is int and 1 <= count <= 100, f'{cid}: invalid event_count')
    require(count == case['evidence_count'], f'{cid}: evidence/event count mismatch')
    other = recipe.get('other_rules_generated')
    require(isinstance(other, list) and all(r in RULE_COUNTS and r != rule for r in other),
            f'{cid}: invalid other rules')
    require(text_field(recipe.get('timestamp_utc')), f'{cid}: missing timestamp')
    try:
        start = datetime.fromisoformat(recipe['timestamp_utc'])
    except ValueError as exc:
        raise ValueError(f'{cid}: invalid timestamp') from exc
    require(start.utcoffset() == timedelta(0), f'{cid}: timestamp must be UTC')
    entity = case['entity']
    events = []
    for i in range(count):
        event = {'timestamp': (start + timedelta(seconds=i)).astimezone(timezone.utc).isoformat(),
                 'source': 'synthetic-evaluation', 'event_id': f'{cid}-{i}'}
        if rule in ('CSAI-001', 'CSAI-002'):
            account = 0 if rule == 'CSAI-001' else (3 if i == count - 1 else i % 3)
            event.update(event_type='login_failed', src_ip=entity, username=f'demo-{account}')
        elif rule == 'CSAI-003':
            event.update(event_type='ot_setpoint_change', asset=entity, authorized='false', value='1')
        else:
            event.update(event_type='malware_detected', asset=entity)
        events.append(event)
    alerts = detect(normalize(events), **PARAMETERS)
    target = [a for a in alerts if a['rule_id'] == rule]
    require(len(target) == 1, f'{cid}: expected exactly one target alert')
    a = target[0]
    require(all(a[k] == case[k] for k in ('rule_id', 'severity', 'entity', 'evidence_count')),
            f'{cid}: reconstructed alert differs from dataset')
    require(Counter(x['rule_id'] for x in alerts if x['rule_id'] != rule) == Counter(other),
            f'{cid}: unexpected additional alerts')
    return a


def validate_dataset(data):
    """Validate the frozen design and reproduce every target alert before scoring."""
    require(isinstance(data, dict), 'dataset must be an object')
    for key, expected in {'dataset_version': '1.0.0', 'protocol_version': '1.0.0',
                          'evaluation_unit': 'alert'}.items():
        require(data.get(key) == expected, f'invalid {key}')
    require(data.get('synthetic') is True, 'synthetic dataset required')
    require(data.get('engine_parameters') == PARAMETERS, 'unexpected engine parameters')
    cases = data.get('cases')
    require(isinstance(cases, list) and len(cases) == 240, 'expected 240 cases')
    seen = set()
    counts = Counter()
    pairs = []
    for case in cases:
        require(isinstance(case, dict), 'case must be an object')
        for key in ('case_id', 'group', 'scenario_family', 'rule_id', 'severity',
                    'context', 'label_rationale', 'entity'):
            require(text_field(case.get(key)), f'missing or invalid {key}')
        cid = case['case_id']
        require(cid not in seen, f'duplicate case ID: {cid}')
        seen.add(cid)
        rule, group = case['rule_id'], case['group']
        require(rule in RULE_COUNTS and group in ('main', 'challenge'), f'{cid}: invalid rule/group')
        require(case['severity'] in ('medium', 'high'), f'{cid}: invalid severity')
        n = case.get('evidence_count')
        require(type(n) is int and 1 <= n <= 100, f'{cid}: invalid evidence count')
        require('expected_anomaly' in case, f'{cid}: missing expected_anomaly')
        label = case['expected_anomaly']
        require((group == 'main' and type(label) is int and label in (0, 1)) or
                (group == 'challenge' and label is None), f'{cid}: invalid label')
        counts[group, rule, label] += 1
        pairs.append((case, reconstruct_alert(case)))
    for rule, n in RULE_COUNTS.items():
        require(counts['main', rule, 0] == n and counts['main', rule, 1] == n and
                counts['challenge', rule, None] == 10, f'{rule}: invalid group distribution')
    return pairs


def ratio(n, d):
    return n / d if d else None


def metrics(rows):
    """Metrics for labeled cases only; never assign labels to challenges."""
    require(all(type(r['expected_anomaly']) is int and r['expected_anomaly'] in (0, 1)
                and type(r['predicted_anomaly']) is bool for r in rows), 'invalid metric rows')
    tp = sum(r['expected_anomaly'] == 1 and r['predicted_anomaly'] for r in rows)
    tn = sum(r['expected_anomaly'] == 0 and not r['predicted_anomaly'] for r in rows)
    fp = sum(r['expected_anomaly'] == 0 and r['predicted_anomaly'] for r in rows)
    fn = sum(r['expected_anomaly'] == 1 and not r['predicted_anomaly'] for r in rows)
    formulas = {'accuracy': (tp + tn, len(rows)), 'precision': (tp, tp + fp),
                'recall': (tp, tp + fn), 'f1': (2 * tp, 2 * tp + fp + fn),
                'fpr': (fp, fp + tn), 'fnr': (fn, fn + tp)}
    result = {'count': len(rows), 'tp': tp, 'tn': tn, 'fp': fp, 'fn': fn,
              'metrics': {k: ratio(*v) for k, v in formulas.items()},
              'metric_fractions': {k: {'numerator': v[0], 'denominator': v[1]}
                                   for k, v in formulas.items()}}
    labels = [r['expected_anomaly'] for r in rows]
    scores = [-r['decision_score'] for r in rows]
    result['roc_auc'] = float(roc_auc_score(labels, scores)) if len(set(labels)) == 2 else None
    result['average_precision'] = float(average_precision_score(labels, scores)) if len(set(labels)) == 2 else None
    return result


def score_summary(rows):
    values = np.asarray([r['decision_score'] for r in rows], dtype=float)
    flagged = sum(r['predicted_anomaly'] for r in rows)
    return {'count': len(rows), 'flagged': flagged, 'flagged_fraction': ratio(flagged, len(rows)),
            'min': float(values.min()) if len(rows) else None,
            'median': float(np.median(values)) if len(rows) else None,
            'max': float(values.max()) if len(rows) else None}


def by_field(rows, field, summarize):
    groups = defaultdict(list)
    for row in rows:
        groups[row[field]].append(row)
    return {key: summarize(groups[key]) for key in sorted(groups)}


def feature_audit(main, challenge):
    """Measure repeated vectors and the deterministic contextual-label ceiling."""
    def vector(row):
        return tuple(row['features'][name] for name in anomaly.FEATURE_NAMES)
    groups = defaultdict(Counter)
    for r in main:
        groups[vector(r)][r['expected_anomaly']] += 1
    # Reconstruct the documented synthetic reference distribution, not private data.
    rng = np.random.default_rng(42)
    n = 500
    evidence = np.clip(rng.poisson(2, n), 0, 100)
    high = rng.binomial(1, .15, n)
    categories = rng.choice(3, n, p=[.75, .15, .10])
    training = set(map(tuple, np.column_stack((evidence, high, categories == 0,
                                              categories == 1, categories == 2)).astype(float)))
    majority = sum(max(c.values()) for c in groups.values())
    collisions = sum(sum(c.values()) for c in groups.values() if len(c) == 2)
    all_rows = main + challenge
    return {'main_unique_vectors': len(groups),
            'all_unique_vectors': len(set(map(vector, all_rows))),
            'main_repeated_cases_beyond_first': len(main) - len(groups),
            'main_cases_in_mixed_label_vectors': collisions,
            'main_mixed_label_vectors': sum(len(c) == 2 for c in groups.values()),
            'main_context_accuracy_upper_bound': ratio(majority, len(main)),
            'main_majority_correct_ceiling_count': majority,
            'reference_training_unique_vectors_reconstructed': len(training),
            'main_cases_with_training_vector_match': sum(vector(r) in training for r in main),
            'main_unique_vectors_with_training_match': sum(v in training for v in groups),
            'challenge_cases_with_training_vector_match': sum(vector(r) in training for r in challenge),
            'vectors': [{'features': dict(zip(anomaly.FEATURE_NAMES, v)),
                         'typical': c[0], 'atypical': c[1]} for v, c in sorted(groups.items())],
            'note': 'Feature coincidences are not necessarily leakage. The ceiling is empirical, '
                    'specific to these contextual labels, not a measured model score.'}


def evaluate_dataset(data):
    pairs = validate_dataset(data)
    matrix = np.vstack([anomaly.alert_features(a) for _, a in pairs])
    model = anomaly.demo_model()
    scores = model.decision_function(matrix)
    decisions = model.predict(matrix)
    require(scores.shape == (len(pairs),) and decisions.shape == (len(pairs),) and
            np.isfinite(scores).all() and np.isin(decisions, [-1, 1]).all(), 'invalid model outputs')
    rows = []
    for (case, _), vector, score, decision in zip(pairs, matrix, scores, decisions):
        row = {k: case[k] for k in ('case_id', 'group', 'rule_id', 'scenario_family', 'expected_anomaly')}
        row.update(decision_score=float(score), predicted_anomaly=bool(decision == -1),
                   features=dict(zip(anomaly.FEATURE_NAMES, map(float, vector))))
        rows.append(row)
    main = [r for r in rows if r['group'] == 'main']
    challenge = [r for r in rows if r['group'] == 'challenge']
    def summarize(labeled):
        return {**metrics(labeled), 'scores': score_summary(labeled)}
    return {'main': {'overall': summarize(main), 'by_rule': by_field(main, 'rule_id', summarize),
                     'by_family': by_field(main, 'scenario_family', summarize)},
            'challenge': {'overall': score_summary(challenge),
                          'by_rule': by_field(challenge, 'rule_id', score_summary),
                          'by_family': by_field(challenge, 'scenario_family', score_summary)},
            'feature_audit': feature_audit(main, challenge), 'cases': rows}


def generate_report(dataset_path=DATASET, *, commit=None):
    """Read exact frozen bytes, evaluate once and capture reproducibility metadata."""
    raw = Path(dataset_path).read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    require(digest == FROZEN_SHA256, 'dataset SHA-256 differs from frozen v1.0.0')
    if commit is not None:
        require(isinstance(commit, str) and re.fullmatch(r'[0-9a-f]{40}', commit) is not None,
                'commit must be a full 40-character Git SHA')
    data = json.loads(raw)
    model_source = Path(anomaly.__file__).read_bytes()
    results = evaluate_dataset(data)
    return {'report_schema_version': '1.0.0', 'dataset_version': data['dataset_version'],
            'protocol_version': data['protocol_version'], 'dataset_sha256': digest,
            'engine_version': VERSION, 'commit_supplied_by_operator': commit,
            'reference_model_source_sha256': hashlib.sha256(model_source).hexdigest(),
            'environment': {'python': platform.python_version(), 'platform': platform.platform(),
                            **{p: version(p) for p in ('numpy', 'scikit-learn', 'scipy', 'joblib', 'threadpoolctl')}},
            'reference_model': {'training_seed': 42, 'random_state': 42, 'n_estimators': 100,
                                'contamination': 0.1, 'training_vectors': 500,
                                'feature_names': list(anomaly.FEATURE_NAMES)},
            'engine_parameters': PARAMETERS.copy(), 'evaluation_unit': 'alert',
            'label_scope': 'synthetic contextual atypicality, not attack or incident',
            'limitations': ['Not a feature-rarity benchmark or external operational validation.',
                            'Context labels are not model inputs; repeated vectors are intentional.',
                            'Challenges have no labels and are excluded from classification metrics.',
                            'The supplied commit is not independently verified by this module.',
                            'A single run does not establish reproducibility across processes or environments.'],
            **results}


def write_report(report, output_path):
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    content = json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + '\n'
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', newline='\n',
                                         dir=path.parent, delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(content)
        temporary.replace(path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dataset', type=Path, default=DATASET)
    parser.add_argument('--output', type=Path, default=OUTPUT)
    parser.add_argument('--commit', help='Full Git SHA of evaluated checkout, supplied by operator')
    args = parser.parse_args()
    require(args.dataset.resolve() != args.output.resolve(), 'output must not overwrite dataset')
    report = generate_report(args.dataset, commit=args.commit)
    write_report(report, args.output)
    print(f'Report: {args.output}')


if __name__ == '__main__':
    main()
