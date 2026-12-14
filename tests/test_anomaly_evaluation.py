"""Contract tests for the contextual anomaly evaluator, not model efficacy."""

from collections import Counter
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
import pytest

from src import anomaly_evaluation as evaluation


DATASET = Path(__file__).resolve().parents[1] / 'data/anomaly_evaluation_v1.0.0.json'


@pytest.fixture(scope='module')
def frozen_data():
    raw = DATASET.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == evaluation.FROZEN_SHA256
    return json.loads(raw)


class ReferenceStub:
    """Deterministic test double; no fitting or reference-model scoring."""

    def decision_function(self, matrix):
        assert matrix.shape == (240, 5)
        assert np.isfinite(matrix).all()
        # Include a negative score close to zero to test unrounded decisions.
        return np.where(matrix[:, 1] == 1, -0.000001, 0.2)

    def predict(self, matrix):
        return np.where(matrix[:, 1] == 1, -1, 1)


@pytest.fixture
def stub_model(monkeypatch):
    model = ReferenceStub()
    monkeypatch.setattr(evaluation.anomaly, 'demo_model', lambda: model)
    return model


def test_frozen_dataset_reconstructs_all_alerts(frozen_data):
    pairs = evaluation.validate_dataset(frozen_data)
    assert len(pairs) == 240
    assert len({case['case_id'] for case, _ in pairs}) == 240
    assert len({alert['id'] for _, alert in pairs}) == 240
    assert Counter(case['group'] for case, _ in pairs) == {'main': 200, 'challenge': 40}
    counts = Counter((case['group'], case['rule_id'], case['expected_anomaly'])
                     for case, _ in pairs)
    for rule, count in evaluation.RULE_COUNTS.items():
        assert counts['main', rule, 0] == count
        assert counts['main', rule, 1] == count
        assert counts['challenge', rule, None] == 10
    for case, alert in pairs:
        for key in ('rule_id', 'severity', 'entity', 'evidence_count'):
            assert alert[key] == case[key]


@pytest.mark.parametrize('field,value', [
    ('synthetic', False), ('dataset_version', '9.0.0'),
    ('protocol_version', '9.0.0'), ('evaluation_unit', 'event'),
    ('engine_parameters', {'window_minutes': 1}), ('cases', []),
])
def test_reject_invalid_dataset_metadata(frozen_data, field, value):
    data = deepcopy(frozen_data)
    data[field] = value
    with pytest.raises(ValueError):
        evaluation.validate_dataset(data)


@pytest.mark.parametrize('field,value', [
    ('expected_anomaly', True), ('expected_anomaly', None),
    ('expected_anomaly', 2), ('evidence_count', -1),
    ('evidence_count', 101), ('evidence_count', True),
    ('rule_id', 'unknown'), ('severity', 'low'),
    ('group', 'unknown'), ('context', ''), ('event_recipe', None),
])
def test_reject_invalid_case(frozen_data, field, value):
    data = deepcopy(frozen_data)
    case = next(c for c in data['cases'] if c['group'] == 'main')
    case[field] = value
    with pytest.raises(ValueError):
        evaluation.validate_dataset(data)


def test_reject_duplicate_case_id(frozen_data):
    data = deepcopy(frozen_data)
    data['cases'][1]['case_id'] = data['cases'][0]['case_id']
    with pytest.raises(ValueError, match='duplicate case ID'):
        evaluation.validate_dataset(data)


def test_reject_labeled_challenge(frozen_data):
    data = deepcopy(frozen_data)
    next(c for c in data['cases'] if c['group'] == 'challenge')['expected_anomaly'] = 1
    with pytest.raises(ValueError, match='invalid label'):
        evaluation.validate_dataset(data)


def test_reject_changed_label_distribution(frozen_data):
    data = deepcopy(frozen_data)
    case = next(c for c in data['cases'] if c['group'] == 'main')
    case['expected_anomaly'] = 1 - case['expected_anomaly']
    with pytest.raises(ValueError, match='invalid group distribution'):
        evaluation.validate_dataset(data)


@pytest.mark.parametrize('field,value', [
    ('timestamp_utc', '2026-01-01T00:00:00'),
    ('event_count', 0), ('other_rules_generated', ['unknown']),
])
def test_reject_invalid_recipe(frozen_data, field, value):
    data = deepcopy(frozen_data)
    data['cases'][0]['event_recipe'][field] = value
    with pytest.raises(ValueError):
        evaluation.validate_dataset(data)


def test_reject_reconstruction_mismatch(frozen_data):
    case = deepcopy(next(c for c in frozen_data['cases'] if c['rule_id'] == 'CSAI-003'))
    case['severity'] = 'medium'
    with pytest.raises(ValueError, match='reconstructed alert differs'):
        evaluation.reconstruct_alert(case)


def metric_row(label, decision, score):
    return {'expected_anomaly': label, 'predicted_anomaly': decision,
            'decision_score': score}


def test_confusion_matrix_and_metric_fractions():
    rows = [metric_row(1, True, -0.3), metric_row(0, False, 0.3),
            metric_row(0, True, -0.2), metric_row(1, False, 0.2)]
    result = evaluation.metrics(rows)
    assert [result[k] for k in ('tp', 'tn', 'fp', 'fn')] == [1, 1, 1, 1]
    assert all(v == 0.5 for v in result['metrics'].values())
    assert result['metric_fractions']['f1'] == {'numerator': 2, 'denominator': 4}
    assert result['metric_fractions']['accuracy'] == {'numerator': 2, 'denominator': 4}
    assert result['roc_auc'] == pytest.approx(0.75)
    assert result['average_precision'] == pytest.approx(5 / 6)


def test_undefined_metrics_and_empty_summary():
    result = evaluation.metrics([metric_row(0, False, 0.3)])
    for key in ('precision', 'recall', 'f1', 'fnr'):
        assert result['metrics'][key] is None
    assert result['metrics']['accuracy'] == 1.0
    assert result['metrics']['fpr'] == 0.0
    assert result['roc_auc'] is None and result['average_precision'] is None
    assert all(v is None for v in evaluation.metrics([])['metrics'].values())
    assert evaluation.score_summary([]) == {
        'count': 0, 'flagged': 0, 'flagged_fraction': None,
        'min': None, 'median': None, 'max': None,
    }


def test_unlabeled_cases_cannot_enter_metrics():
    with pytest.raises(ValueError, match='invalid metric rows'):
        evaluation.metrics([metric_row(None, True, -0.1)])


def test_report_partition_and_feature_ceiling(frozen_data, stub_model):
    result = evaluation.evaluate_dataset(frozen_data)
    main = result['main']['overall']
    challenge = result['challenge']['overall']
    assert main['count'] == 200
    assert sum(main[k] for k in ('tp', 'tn', 'fp', 'fn')) == 200
    assert challenge['count'] == 40
    assert 'metrics' not in challenge and 'tp' not in challenge
    assert sum(r['count'] for r in result['main']['by_rule'].values()) == 200
    assert sum(r['count'] for r in result['main']['by_family'].values()) == 200
    assert sum(r['count'] for r in result['challenge']['by_rule'].values()) == 40
    assert sum(r['count'] for r in result['challenge']['by_family'].values()) == 40
    audit = result['feature_audit']
    assert audit['main_unique_vectors'] == 10
    assert audit['main_repeated_cases_beyond_first'] == 190
    assert audit['main_majority_correct_ceiling_count'] == 108
    assert audit['main_context_accuracy_upper_bound'] == pytest.approx(0.54)
    assert len(result['cases']) == 240
    for row in result['cases']:
        assert row['predicted_anomaly'] == (row['features']['severity_high'] == 1)
        if row['predicted_anomaly']:
            assert row['decision_score'] == -0.000001
        if row['group'] == 'challenge':
            assert row['expected_anomaly'] is None


@pytest.mark.parametrize('bad_output', ['nan', 'shape', 'decision'])
def test_reject_invalid_model_outputs(frozen_data, stub_model, monkeypatch, bad_output):
    if bad_output == 'nan':
        monkeypatch.setattr(stub_model, 'decision_function', lambda x: np.full(len(x), np.nan))
    elif bad_output == 'shape':
        monkeypatch.setattr(stub_model, 'decision_function', lambda x: np.zeros(1))
    else:
        monkeypatch.setattr(stub_model, 'predict', lambda x: np.zeros(len(x)))
    with pytest.raises(ValueError, match='invalid model outputs'):
        evaluation.evaluate_dataset(frozen_data)


def test_frozen_hash_rejects_changed_bytes(tmp_path, monkeypatch):
    altered = tmp_path / 'dataset.json'
    altered.write_bytes(DATASET.read_bytes() + b' ')
    def must_not_score():
        pytest.fail('model called before dataset hash validation')
    monkeypatch.setattr(evaluation.anomaly, 'demo_model', must_not_score)
    with pytest.raises(ValueError, match='SHA-256'):
        evaluation.generate_report(altered)


def test_invalid_commit_rejected(monkeypatch):
    def must_not_score():
        pytest.fail('model called before commit format validation')
    monkeypatch.setattr(evaluation.anomaly, 'demo_model', must_not_score)
    with pytest.raises(ValueError, match='full 40-character Git SHA'):
        evaluation.generate_report(DATASET, commit='abc')


def test_report_metadata_and_deterministic_serialization(tmp_path, stub_model):
    commit = 'a' * 40
    first = evaluation.generate_report(DATASET, commit=commit)
    second = evaluation.generate_report(DATASET, commit=commit)
    assert first['dataset_sha256'] == evaluation.FROZEN_SHA256
    assert first['commit_supplied_by_operator'] == commit
    assert first['reference_model_source_sha256'] == hashlib.sha256(
        Path(evaluation.anomaly.__file__).read_bytes()).hexdigest()
    assert first['reference_model']['feature_names'] == list(evaluation.anomaly.FEATURE_NAMES)
    assert first['environment']['scikit-learn']
    a, b = tmp_path / 'a.json', tmp_path / 'nested' / 'b.json'
    evaluation.write_report(first, a)
    evaluation.write_report(second, b)
    assert a.read_bytes() == b.read_bytes()
    assert json.loads(a.read_bytes()) == first


def test_write_report_rejects_nan_without_overwriting(tmp_path):
    path = tmp_path / 'report.json'
    path.write_text('original', encoding='utf-8')
    with pytest.raises(ValueError):
        evaluation.write_report({'score': float('nan')}, path)
    assert path.read_text(encoding='utf-8') == 'original'


def test_cli_refuses_to_overwrite_dataset(tmp_path, monkeypatch):
    path = tmp_path / 'dataset.json'
    path.write_bytes(DATASET.read_bytes())
    monkeypatch.setattr(sys, 'argv', ['anomaly_evaluation', '--dataset', str(path),
                                     '--output', str(path)])
    with pytest.raises(ValueError, match='output must not overwrite dataset'):
        evaluation.main()
    assert path.read_bytes() == DATASET.read_bytes()
