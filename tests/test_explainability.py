"""XAI protocol v1.0.0: sensitivity checks, not operational efficacy tests."""
from collections import Counter
from copy import deepcopy
import hashlib
import json
from pathlib import Path

import numpy as np
import pytest

from src import anomaly, explainability as xai

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / 'data/anomaly_evaluation_v1.0.0.json'
BASELINE = ROOT / 'reports/anomaly_evaluation_v1.0.0.json'
MODEL_SOURCE = ROOT / 'src/anomaly.py'
FROZEN = {
    DATASET: 'f010aff653f4506b0d07acea5ad4878f353c93b4013ace813361f04bb9d67bc1',
    BASELINE: 'ec09770990a1ea3d4f24624ee578fbfb97102adfad4b10e725d700c7932c6346',
    MODEL_SOURCE: '2cb4e39e93325b61c57257965b25fdfeff66bc6e9bc095b90c48fb00ba2d337a',
}
ATOL = 1e-12
NAMES = ('evidence_count', 'severity_high', 'rule_auth', 'rule_ot', 'rule_malware')
REFERENCE = np.array([2., 0., 1., 0., 0.])
BLOCKS = (('evidence_count', (0,)), ('severity_high', (1,)),
          ('rule_category', (2, 3, 4)))


def make_alert(rule='CSAI-001', severity='medium', count=5, alert_id='synthetic-id'):
    return {'id': alert_id, 'rule_id': rule, 'severity': severity,
            'evidence_count': count, 'entity': 'synthetic-private-entity',
            'evidence': [{'username': 'synthetic-private-user'}]}


def vector(fields):
    assert tuple(fields) == NAMES
    return np.array([fields[name] for name in NAMES], dtype=float)


def frozen_hashes():
    return {path: hashlib.sha256(path.read_bytes()).hexdigest() for path in FROZEN}


@pytest.fixture(scope='module')
def historical():
    assert frozen_hashes() == FROZEN
    data = json.loads(DATASET.read_bytes())
    assert data['synthetic'] is True
    assert len(data['cases']) == 240
    assert Counter(c['group'] for c in data['cases']) == {'main': 200, 'challenge': 40}
    return data


@pytest.fixture(scope='module')
def support():
    # Independently reproduce the frozen generator; no evaluation labels used.
    rng = np.random.default_rng(42)
    n = 500
    counts = np.clip(rng.poisson(2, n), 0, 100)
    high = rng.binomial(1, .15, n)
    category = rng.choice(3, n, p=[.75, .15, .10])
    return frozenset((float(c), float(h), float(k == 0), float(k == 1),
                      float(k == 2)) for c, h, k in zip(counts, high, category))


def check_explanation(alert, result, model, training_support):
    """Verify independent oracle for XAI-01 through XAI-05 and XAI-11."""
    assert result['status'] == 'available'
    assert result['reason'] is None
    assert result['alert_id'] == alert['id']
    assert result['schema_version'] == '1.0.0'
    assert result['method'] == 'reference_block_perturbation_v1'
    assert result['human_review_required'] is True
    observed = anomaly.alert_features(alert)
    np.testing.assert_array_equal(vector(result['features']), observed)
    np.testing.assert_array_equal(vector(result['reference_features']), REFERENCE)
    assert result['observed_in_training_support'] == (tuple(observed) in training_support)
    assert result['reference_in_training_support'] == (tuple(REFERENCE) in training_support)
    rows = [observed, REFERENCE]
    for _, indices in BLOCKS:
        row = observed.copy()
        row[list(indices)] = REFERENCE[list(indices)]
        rows.append(row)
    matrix = np.vstack(rows)
    scores = model.decision_function(matrix)
    predictions = model.predict(matrix)
    assert result['decision_score'] == pytest.approx(scores[0], abs=ATOL, rel=0)
    assert result['demo_anomaly'] is bool(predictions[0] == -1)
    assert result['reference_score'] == pytest.approx(scores[1], abs=ATOL, rel=0)
    assert result['reference_demo_anomaly'] is bool(predictions[1] == -1)
    assert len(result['contrasts']) == 3
    for i, (contrast, (block, indices)) in enumerate(zip(result['contrasts'], BLOCKS), 2):
        actual = vector(contrast['hypothetical_features'])
        np.testing.assert_array_equal(actual, matrix[i])
        assert xai.valid_vector(actual)
        assert sum(actual[2:]) == 1
        assert contrast['block'] == block
        assert contrast['block_features'] == [NAMES[j] for j in indices]
        assert contrast['hypothetical'] is True
        assert contrast['decision_score'] == pytest.approx(scores[i], abs=ATOL, rel=0)
        delta = float(scores[i] - scores[0])
        assert contrast['delta'] == pytest.approx(delta, abs=ATOL, rel=0)
        direction = ('no_detectable_change' if abs(delta) <= ATOL else
                     'less_atypical' if delta > 0 else 'more_atypical')
        assert contrast['direction'] == direction
        assert contrast['demo_anomaly'] is bool(predictions[i] == -1)
        assert contrast['prediction_changed'] is bool(predictions[i] != predictions[0])
        assert contrast['in_training_support'] == (tuple(actual) in training_support)
    json.dumps(result, allow_nan=False)


@pytest.mark.parametrize('rule,severity,count', [
    ('CSAI-001', 'medium', 5), ('CSAI-002', 'high', 4),
    ('CSAI-003', 'high', 1), ('CSAI-004', 'high', 1),
    ('CSAI-001', 'medium', 0), ('CSAI-002', 'high', 100),
    ('CSAI-002', 'high', 101), ('CSAI-001', 'medium', 2),
])
def test_real_model_contrasts(rule, severity, count, support):
    alert = make_alert(rule, severity, count)
    before = deepcopy(alert)
    model = anomaly.demo_model()
    result = xai.explain_alert(alert)
    check_explanation(alert, result, model, support)
    assert alert == before
    assert result['evidence_count_clipped'] is (count > 100)


@pytest.mark.parametrize('value', [
    [2, 0, 1, 0, 0], [0, 1, 0, 1, 0], [100, 1, 0, 0, 1],
])
def test_valid_feature_domain(value):
    assert xai.valid_vector(value)


@pytest.mark.parametrize('value', [
    [1, 0, 1, 0], [1, 0, 1, 0, 0, 0], [-1, 0, 1, 0, 0],
    [101, 0, 1, 0, 0], [1.5, 0, 1, 0, 0], [1, 2, 1, 0, 0],
    [1, 0, 1, 1, 0], [1, 0, 0, 0, 0], [1, 0, .5, .5, 0],
    [np.nan, 0, 1, 0, 0], [np.inf, 0, 1, 0, 0],
])
def test_invalid_feature_domain(value):
    assert not xai.valid_vector(value)


@pytest.mark.parametrize('patch,reason', [
    ({'id': None}, 'missing_or_invalid_alert_id'),
    ({'id': ''}, 'missing_or_invalid_alert_id'),
    ({'id': '  '}, 'missing_or_invalid_alert_id'),
    ({'id': 42}, 'missing_or_invalid_alert_id'),
    ({'rule_id': 'unknown'}, 'unknown_rule'),
    ({'rule_id': None}, 'unknown_rule'),
    ({'severity': None}, 'missing_or_invalid_severity'),
    ({'severity': 'low'}, 'missing_or_invalid_severity'),
    ({'evidence_count': None}, 'missing_or_invalid_evidence_count'),
    ({'evidence_count': True}, 'missing_or_invalid_evidence_count'),
    ({'evidence_count': np.bool_(False)}, 'missing_or_invalid_evidence_count'),
    ({'evidence_count': -1}, 'missing_or_invalid_evidence_count'),
    ({'evidence_count': 2.0}, 'missing_or_invalid_evidence_count'),
    ({'evidence_count': 1.5}, 'missing_or_invalid_evidence_count'),
    ({'evidence_count': '5'}, 'missing_or_invalid_evidence_count'),
    ({'evidence_count': float('nan')}, 'missing_or_invalid_evidence_count'),
    ({'evidence_count': float('inf')}, 'missing_or_invalid_evidence_count'),
])
def test_invalid_alert_returns_unavailable_without_model(patch, reason, monkeypatch):
    def forbidden():
        pytest.fail('invalid alert must not reach the model')
    monkeypatch.setattr(xai, 'demo_model', forbidden)
    result = xai.explain_alert({**make_alert(), **patch})
    assert result['status'] == 'unavailable'
    assert result['reason'] == reason
    assert result['contrasts'] == []
    for field in ('decision_score', 'demo_anomaly', 'reference_score', 'features'):
        assert result[field] is None
    assert result['human_review_required'] is True
    json.dumps(result, allow_nan=False)


@pytest.mark.parametrize('field', ['id', 'rule_id', 'severity', 'evidence_count'])
def test_missing_required_field(field):
    alert = make_alert()
    del alert[field]
    result = xai.explain_alert(alert)
    assert result['status'] == 'unavailable'
    assert result['reason']
    assert result['decision_score'] is None


@pytest.mark.parametrize('value', [None, [], 'not-an-alert', 12])
def test_non_mapping_alert(value):
    assert xai.explain_alert(value)['reason'] == 'invalid_alert'


def test_identity_and_shared_auth_category():
    a = xai.explain_alert(make_alert(count=2, alert_id='first'))
    b = xai.explain_alert(make_alert(rule='CSAI-002', count=2, alert_id='second'))
    assert a['decision_score'] == pytest.approx(a['reference_score'], abs=ATOL, rel=0)
    for contrast in a['contrasts']:
        assert contrast['delta'] == pytest.approx(0, abs=ATOL, rel=0)
        assert contrast['direction'] == 'no_detectable_change'
        assert contrast['prediction_changed'] is False
    assert {k: v for k, v in a.items() if k != 'alert_id'} == {
        k: v for k, v in b.items() if k != 'alert_id'}


def test_support_matches_generator(support):
    assert xai.reference_support() == support
    assert tuple(REFERENCE) in support


def test_clipping_and_outside_support_warnings():
    result = xai.explain_alert(make_alert('CSAI-004', 'high', 101))
    assert result['features']['evidence_count'] == 100.0
    assert result['evidence_count_clipped'] is True
    assert result['observed_in_training_support'] is False
    assert any('100' in warning for warning in result['limitations'])
    assert any('sem coincidência' in warning for warning in result['limitations'])


def test_privacy_and_communication():
    alert = make_alert()
    alert.update(expected_anomaly=1, scenario_family='private-family',
                 context='private-context', raw_event='private-raw-log')
    result = xai.explain_alert(alert)
    assert result == xai.explain_alert(make_alert())
    serialized = json.dumps(result, ensure_ascii=False, allow_nan=False)
    for value in ('synthetic-private-entity', 'synthetic-private-user',
                  'private-family', 'private-context', 'private-raw-log'):
        assert value not in serialized
    for key in ('entity', 'evidence', 'username', 'context', 'raw_event',
                'expected_anomaly', 'scenario_family', 'attack_probability'):
        assert key not in result
    warnings = ' '.join(result['limitations']).lower()
    for phrase in ('não é shap', 'atribuição causal', 'não é probabilidade de ataque',
                   'não equivale a anonimização', 'nem autoriza alteração automática'):
        assert phrase in warnings
    assert result['human_review_required'] is True


def test_batch_order_empty_and_repeatability():
    alerts = [make_alert(alert_id='one'), {}, make_alert('CSAI-004', 'high', 1, 'two')]
    assert xai.explain_alerts([]) == []
    results = xai.explain_alerts(alerts)
    assert [r['alert_id'] for r in results] == ['one', None, 'two']
    assert [r['status'] for r in results] == ['available', 'unavailable', 'available']
    assert results == xai.explain_alerts(alerts)


class NearZeroStub:
    """Unit test double, deliberately gives scores lost by display rounding."""
    def decision_function(self, matrix):
        return np.where(matrix[:, 1] == 1, -1e-7, 1e-7)

    def predict(self, matrix):
        return np.where(matrix[:, 1] == 1, -1, 1)


def test_unrounded_score_and_prediction(monkeypatch):
    monkeypatch.setattr(xai, 'demo_model', NearZeroStub)
    result = xai.explain_alert(make_alert('CSAI-003', 'high', 1))
    assert result['decision_score'] == -1e-7
    assert result['demo_anomaly'] is True
    severity = result['contrasts'][1]
    assert severity['delta'] == pytest.approx(2e-7, abs=ATOL, rel=0)
    assert severity['prediction_changed'] is True


@pytest.mark.parametrize('scores,predictions', [
    ([0.] * 4, [1] * 5), ([float('nan')] * 5, [1] * 5),
    ([float('inf')] * 5, [1] * 5), ([0.] * 5, [1] * 4),
    ([0.] * 5, [0] * 5),
])
def test_invalid_model_outputs_fail_explicitly(scores, predictions, monkeypatch):
    class BrokenModel:
        def decision_function(self, matrix):
            return np.array(scores)

        def predict(self, matrix):
            return np.array(predictions)

    monkeypatch.setattr(xai, 'demo_model', BrokenModel)
    with pytest.raises(ValueError, match='Invalid model output'):
        xai.explain_alert(make_alert())


def check_historical_alerts(alerts, support):
    """Compare in one environment before and after XAI; no threshold tuning."""
    assert len(alerts) == 240
    assert len({a['id'] for a in alerts}) == 240
    original = deepcopy(alerts)
    model = anomaly.demo_model()
    matrix = np.vstack([anomaly.alert_features(a) for a in alerts])
    scores = model.decision_function(matrix).copy()
    predictions = model.predict(matrix).copy()
    hashes = frozen_hashes()
    results = xai.explain_alerts(alerts)
    assert len(results) == 240
    assert all(r['status'] == 'available' for r in results)
    assert sum(len(r['contrasts']) for r in results) == 720
    np.testing.assert_allclose([r['decision_score'] for r in results], scores, atol=ATOL, rtol=0)
    np.testing.assert_array_equal([r['demo_anomaly'] for r in results], predictions == -1)
    # Verify every contrast against an independent batched calculation.
    rows = np.repeat(matrix, 3, axis=0)
    for i, (_, indices) in enumerate(BLOCKS):
        rows[i::3, list(indices)] = REFERENCE[list(indices)]
    flat = [c for r in results for c in r['contrasts']]
    np.testing.assert_array_equal([vector(c['hypothetical_features']) for c in flat], rows)
    hypothetical_scores = model.decision_function(rows)
    hypothetical_predictions = model.predict(rows)
    np.testing.assert_allclose([c['decision_score'] for c in flat], hypothetical_scores,
                               atol=ATOL, rtol=0)
    np.testing.assert_allclose([c['delta'] for c in flat],
                               hypothetical_scores - np.repeat(scores, 3), atol=ATOL, rtol=0)
    np.testing.assert_array_equal([c['prediction_changed'] for c in flat],
                                  hypothetical_predictions != np.repeat(predictions, 3))
    assert all(c['in_training_support'] == (tuple(row) in support)
               for c, row in zip(flat, rows))
    assert all(xai.valid_vector(row) for row in rows)
    assert anomaly.demo_model() is model
    np.testing.assert_allclose(model.decision_function(matrix), scores, atol=ATOL, rtol=0)
    np.testing.assert_array_equal(model.predict(matrix), predictions)
    assert alerts == original
    assert frozen_hashes() == hashes == FROZEN
    json.dumps(results, allow_nan=False)


def test_240_historical_metadata_cases(historical, support):
    # Metadata-only regression: no engine reconstruction in this test.
    alerts = [make_alert(c['rule_id'], c['severity'], c['evidence_count'], c['case_id'])
              for c in historical['cases']]
    check_historical_alerts(alerts, support)


def test_240_reconstructed_engine_alerts(historical, support):
    # Full integration: this MUST run in CI, without stubs or skips.
    from src.anomaly_evaluation import validate_dataset

    pairs = validate_dataset(historical)
    check_historical_alerts([alert for _, alert in pairs], support)
