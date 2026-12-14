"""Evaluate experimental XAI fidelity on the frozen synthetic alert dataset.

Run from repository root: python -m src.xai_evaluation.
Historical comparison is descriptive; no operational or causal validation.
"""
import argparse
from collections import Counter, defaultdict
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import platform
import re

import numpy as np

from src import anomaly, explainability as xai
from src.anomaly_evaluation import DATASET, FROZEN_SHA256, validate_dataset, write_report
from src.version import VERSION

BASELINE = Path('reports/anomaly_evaluation_v1.0.0.json')
OUTPUT = Path('reports/xai_evaluation_v1.0.0.json')
BASELINE_HASH = 'ec09770990a1ea3d4f24624ee578fbfb97102adfad4b10e725d700c7932c6346'
MODEL_HASH = '2cb4e39e93325b61c57257965b25fdfeff66bc6e9bc095b90c48fb00ba2d337a'
NAMES = ('evidence_count', 'severity_high', 'rule_auth', 'rule_ot', 'rule_malware')
REFERENCE = np.array([2., 0., 1., 0., 0.])
BLOCKS = (('evidence_count', (0,)), ('severity_high', (1,)), ('rule_category', (2, 3, 4)))
ATOL = 1e-12


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def close(a, b):
    return bool(np.isclose(a, b, atol=ATOL, rtol=0))


def vector(fields):
    require(set(fields) == set(NAMES), 'unexpected explanation features')
    return np.array([fields[k] for k in NAMES], dtype=float)


def valid(v):
    return bool(v.shape == (5,) and np.isfinite(v).all() and 0 <= v[0] <= 100
                and v[0].is_integer() and np.isin(v[1:], (0, 1)).all() and v[2:].sum() == 1)


def training_support():
    rng = np.random.default_rng(42)
    n = 500
    evidence = np.clip(rng.poisson(2, n), 0, 100)
    high = rng.binomial(1, .15, n)
    category = rng.choice(3, n, p=[.75, .15, .10])
    return set(map(tuple, np.column_stack([evidence, high, category == 0,
                                         category == 1, category == 2]).astype(float)))


def summary(rows):
    available = [r for r in rows if r['status'] == 'available']
    contrasts = [c for r in available for c in r['contrasts']]
    checks = Counter(k for r in rows for k in r['failed_checks'])
    def count(key):
        return sum(c[key] for c in contrasts)
    return {'cases': len(rows), 'available': len(available),
            'coverage': len(available) / len(rows) if rows else None,
            'unavailable_by_reason': dict(Counter(r['reason'] for r in rows if r['status'] != 'available')),
            'cases_without_failed_checks': sum(not r['failed_checks'] for r in rows),
            'failed_checks': dict(checks), 'contrasts': len(contrasts),
            'valid_contrasts': count('valid'), 'supported_contrasts': count('in_training_support'),
            'prediction_changes': count('prediction_changed'),
            'zero_delta_contrasts': sum(abs(c['delta']) <= ATOL for c in contrasts),
            'observed_supported': sum(r['observed_in_training_support'] for r in available),
            'historical_prediction_matches': sum(r['historical_prediction_match'] for r in available),
            'historical_score_matches_atol': sum(r['historical_score_match'] for r in available)}


def generate_report(dataset_path=DATASET, baseline_path=BASELINE, *, commit=None):
    paths = {'dataset': Path(dataset_path), 'baseline': Path(baseline_path),
             'model_source': Path(anomaly.__file__), 'xai_source': Path(xai.__file__)}
    hashes = {k: digest(p) for k, p in paths.items()}
    require(hashes['dataset'] == FROZEN_SHA256, 'frozen dataset hash mismatch')
    require(hashes['baseline'] == BASELINE_HASH, 'historical baseline hash mismatch')
    require(hashes['model_source'] == MODEL_HASH, 'reference model hash mismatch')
    require(tuple(anomaly.FEATURE_NAMES) == NAMES, 'feature order mismatch')
    require(commit is None or re.fullmatch(r'[0-9a-f]{40}', commit), 'invalid full Git SHA')
    data = json.loads(paths['dataset'].read_bytes())
    historical = json.loads(paths['baseline'].read_bytes())
    require(historical['dataset_sha256'] == hashes['dataset'] and
            historical['reference_model_source_sha256'] == hashes['model_source'], 'historical provenance mismatch')
    pairs = validate_dataset(data)
    old = {r['case_id']: r for r in historical['cases']}
    require(len(old) == len(historical['cases']) == len(pairs) and
            set(old) == {c['case_id'] for c, _ in pairs}, 'historical case IDs mismatch')
    model = anomaly.demo_model()
    matrix = np.vstack([anomaly.alert_features(a) for _, a in pairs])
    before = model.decision_function(matrix)
    predictions = model.predict(matrix)
    support = training_support()
    reference_score = float(model.decision_function(REFERENCE.reshape(1, -1))[0])
    reference_prediction = bool(model.predict(REFERENCE.reshape(1, -1))[0] == -1)
    rows = []
    repeated = {}
    for i, (case, alert) in enumerate(pairs):
        h = old[case['case_id']]
        v = matrix[i]
        require(all(h[k] == case[k] for k in ('group', 'rule_id', 'scenario_family', 'expected_anomaly'))
                and np.array_equal(v, vector(h['features'])), 'historical metadata mismatch')
        explanation = xai.explain_alert(alert)
        row = {k: case[k] for k in ('case_id', 'group', 'rule_id')}
        row.update(status=explanation['status'], reason=explanation['reason'], failed_checks=[], contrasts=[])
        failures = row['failed_checks']
        def check(condition, name):
            if not condition:
                failures.append(name)
        if explanation['status'] != 'available':
            failures.append('coverage')
            rows.append(row)
            continue
        score = float(before[i]); prediction = bool(predictions[i] == -1)
        check(explanation['schema_version'] == '1.0.0' and explanation['method'] == 'reference_block_perturbation_v1', 'schema')
        check(explanation['alert_id'] == alert['id'], 'alert_alignment')
        check(np.array_equal(vector(explanation['features']), v) and valid(v), 'observed_features')
        check(close(explanation['decision_score'], score) and explanation['demo_anomaly'] is prediction, 'original_model_fidelity')
        check(np.array_equal(vector(explanation['reference_features']), REFERENCE) and
              close(explanation['reference_score'], reference_score) and
              explanation['reference_demo_anomaly'] is reference_prediction, 'reference_fidelity')
        check(explanation['observed_in_training_support'] is (tuple(v) in support) and
              explanation['reference_in_training_support'] is (tuple(REFERENCE) in support), 'reference_support')
        check(explanation['evidence_count_clipped'] is (alert['evidence_count'] > 100), 'clipping')
        check(explanation['human_review_required'] is True and bool(explanation['limitations']), 'governance')
        check(not {'entity', 'evidence', 'src_ip', 'username', 'events', 'raw'} & set(explanation), 'privacy_fields')
        check(len(explanation['contrasts']) == len(BLOCKS), 'contrast_count')
        row.update(decision_score=score, demo_anomaly=prediction, observed_in_training_support=tuple(v) in support,
                   historical_score_match=close(score, h['decision_score']),
                   historical_prediction_match=prediction == h['predicted_anomaly'],
                   historical_score_absolute_difference=abs(score - h['decision_score']))
        for (name, indices), c in zip(BLOCKS, explanation['contrasts']):
            expected = v.copy(); expected[list(indices)] = REFERENCE[list(indices)]
            actual = vector(c['hypothetical_features'])
            s = float(model.decision_function(expected.reshape(1, -1))[0])
            p = bool(model.predict(expected.reshape(1, -1))[0] == -1)
            delta = s - score
            direction = 'no_detectable_change' if abs(delta) <= ATOL else ('less_atypical' if delta > 0 else 'more_atypical')
            check(c['block'] == name and c['block_features'] == [NAMES[j] for j in indices] and np.array_equal(actual, expected), name + ':block')
            check(valid(actual), name + ':domain')
            check(close(c['decision_score'], s) and close(c['delta'], delta) and c['direction'] == direction, name + ':score_delta')
            check(c['demo_anomaly'] is p and c['prediction_changed'] is (p != prediction), name + ':prediction')
            check(c['in_training_support'] is (tuple(expected) in support) and c['hypothetical'] is True, name + ':support')
            if np.array_equal(expected, v):
                check(close(c['delta'], 0), name + ':identity')
            row['contrasts'].append({'block': name, 'valid': valid(actual), 'delta': float(c['delta']),
                                     'decision_score': float(c['decision_score']),
                                     'in_training_support': c['in_training_support'],
                                     'prediction_changed': c['prediction_changed']})
        # Compare explanations for identical model vectors, excluding alert-specific metadata.
        numerical = [(c['block'], c['decision_score'], c['delta'], c['demo_anomaly']) for c in explanation['contrasts']]
        key = tuple(v)
        if key in repeated:
            previous = repeated[key]
            check(len(previous) == len(numerical) and all(a[0] == b[0] and close(a[1], b[1]) and close(a[2], b[2]) and a[3] == b[3] for a, b in zip(previous, numerical)), 'identical_vector_stability')
        else:
            repeated[key] = numerical
        json.dumps(explanation, allow_nan=False)
        rows.append(row)
    after = model.decision_function(matrix)
    after_predictions = model.predict(matrix)
    same_model = anomaly.demo_model() is model
    no_regression = bool(same_model and np.allclose(before, after, atol=ATOL, rtol=0) and np.array_equal(predictions, after_predictions))
    unchanged = hashes == {k: digest(p) for k, p in paths.items()}
    overall = summary(rows)
    groups = {g: summary([r for r in rows if r['group'] == g]) for g in ('main', 'challenge')}
    by_rule = {rule: summary([r for r in rows if r['rule_id'] == rule]) for rule in sorted({r['rule_id'] for r in rows})}
    return {'report_schema_version': '1.0.0', 'method': xai.METHOD, 'engine_version': VERSION,
            'commit_supplied_by_operator': commit, 'sha256': hashes, 'files_unchanged': unchanged,
            'environment': {'python': platform.python_version(), 'platform': platform.platform(),
                            **{p: version(p) for p in ('numpy', 'scikit-learn', 'scipy', 'joblib', 'threadpoolctl')}},
            'historical_environment': historical['environment'], 'absolute_tolerance': ATOL,
            'reference': dict(zip(NAMES, REFERENCE.tolist())), 'reference_score': reference_score,
            'reference_model': historical['reference_model'], 'same_environment_no_regression': no_regression,
            'identical_vector_groups': len(repeated), 'overall': overall, 'by_group': groups, 'by_rule': by_rule,
            'passed': bool(unchanged and no_regression and overall['available'] == 240 and overall['contrasts'] == 720 and not overall['failed_checks']),
            'limitations': ['Synthetic diagnostic and regression only; no analyst utility or operational validation.',
                            'Historical differences across environments are descriptive, not an acceptance gate.',
                            'Block perturbation is not causal attribution, SHAP or a probability of attack.',
                            'This report covers valid historical alerts; invalid-input tests are separate.',
                            'Field-level privacy checks are not a privacy certification.',
                            'Commit is supplied by operator; not independently verified.'], 'cases': rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dataset', type=Path, default=DATASET)
    parser.add_argument('--baseline', type=Path, default=BASELINE)
    parser.add_argument('--output', type=Path, default=OUTPUT)
    parser.add_argument('--commit')
    args = parser.parse_args()
    protected = (args.dataset, args.baseline, DATASET, BASELINE, Path(anomaly.__file__), Path(xai.__file__), Path(__file__))
    for path in protected:
        require(args.output.resolve() != path.resolve() and not (args.output.exists() and path.exists() and args.output.samefile(path)), 'output must not overwrite protected input')
    require(not args.output.exists(), 'output already exists; choose a new report path')
    report = generate_report(args.dataset, args.baseline, commit=args.commit)
    write_report(report, args.output)
    print(f'Report: {args.output}; passed={report["passed"]}')
    if not report['passed']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
