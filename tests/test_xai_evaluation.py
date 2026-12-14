"""Regression tests for experimental XAI, not operational efficacy."""
from collections import Counter
import json
from pathlib import Path
import sys

import numpy as np
import pytest

from src import xai_evaluation as evaluation

ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / 'data/anomaly_evaluation_v1.0.0.json'
BASELINE = ROOT / 'reports/anomaly_evaluation_v1.0.0.json'
COMMIT = 'a' * 40
BLOCKS = ['evidence_count', 'severity_high', 'rule_category']


@pytest.fixture(scope='module')
def report():
    paths = (DATASET, BASELINE, Path(evaluation.anomaly.__file__),
             Path(evaluation.xai.__file__))
    before = [evaluation.digest(path) for path in paths]
    result = evaluation.generate_report(DATASET, BASELINE, commit=COMMIT)
    assert [evaluation.digest(path) for path in paths] == before
    return result


def test_report_acceptance(report):
    assert report['passed'] is True
    assert report['files_unchanged'] is True
    assert report['same_environment_no_regression'] is True
    assert report['report_schema_version'] == '1.0.0'
    assert report['method'] == 'reference_block_perturbation_v1'
    assert report['commit_supplied_by_operator'] == COMMIT
    assert report['absolute_tolerance'] == 1e-12


def test_frozen_provenance(report):
    assert report['sha256'] == {
        'dataset': evaluation.FROZEN_SHA256,
        'baseline': evaluation.BASELINE_HASH,
        'model_source': evaluation.MODEL_HASH,
        'xai_source': evaluation.digest(evaluation.xai.__file__),
    }
    assert report['historical_environment'] == json.loads(BASELINE.read_bytes())['environment']
    assert {'python', 'numpy', 'scikit-learn', 'scipy', 'joblib', 'threadpoolctl'} <= set(report['environment'])


def test_coverage_and_contrast_counts(report):
    overall = report['overall']
    assert overall['cases'] == overall['available'] == 240
    assert overall['coverage'] == 1
    assert overall['cases_without_failed_checks'] == 240
    assert overall['contrasts'] == overall['valid_contrasts'] == 720
    assert overall['failed_checks'] == overall['unavailable_by_reason'] == {}


@pytest.mark.parametrize('group, count', [('main', 200), ('challenge', 40)])
def test_group_counts(report, group, count):
    result = report['by_group'][group]
    assert result['cases'] == result['available'] == count
    assert result['contrasts'] == result['valid_contrasts'] == count * 3
    assert result['failed_checks'] == {}


@pytest.mark.parametrize('rule, count', [('CSAI-001', 50), ('CSAI-002', 50),
                                        ('CSAI-003', 70), ('CSAI-004', 70)])
def test_rule_counts(report, rule, count):
    result = report['by_rule'][rule]
    assert result['cases'] == result['available'] == count
    assert result['contrasts'] == result['valid_contrasts'] == count * 3


def test_aggregation_matches_case_details(report):
    cases = report['cases']
    contrasts = [c for row in cases for c in row['contrasts']]
    overall = report['overall']
    assert len(cases) == len({row['case_id'] for row in cases}) == 240
    assert Counter(c['block'] for c in contrasts) == dict.fromkeys(BLOCKS, 240)
    for field, key in [('valid', 'valid_contrasts'),
                       ('in_training_support', 'supported_contrasts'),
                       ('prediction_changed', 'prediction_changes')]:
        assert overall[key] == sum(c[field] for c in contrasts)
    assert overall['zero_delta_contrasts'] == sum(abs(c['delta']) <= evaluation.ATOL for c in contrasts)
    assert overall['observed_supported'] == sum(r['observed_in_training_support'] for r in cases)
    for key in ('cases', 'available', 'contrasts', 'valid_contrasts',
                'supported_contrasts', 'prediction_changes', 'zero_delta_contrasts'):
        assert overall[key] == sum(g[key] for g in report['by_group'].values())
        assert overall[key] == sum(g[key] for g in report['by_rule'].values())


def test_scores_and_deltas(report):
    for row in report['cases']:
        assert row['status'] == 'available'
        assert row['failed_checks'] == []
        assert [c['block'] for c in row['contrasts']] == BLOCKS
        assert np.isfinite(row['decision_score'])
        for contrast in row['contrasts']:
            assert contrast['valid'] is True
            assert evaluation.close(contrast['decision_score'] - row['decision_score'], contrast['delta'])


def test_historical_comparison_is_descriptive(report):
    old = {row['case_id']: row for row in json.loads(BASELINE.read_bytes())['cases']}
    for row in report['cases']:
        historical = old[row['case_id']]
        assert row['historical_prediction_match'] == (row['demo_anomaly'] == historical['predicted_anomaly'])
        assert evaluation.close(row['historical_score_absolute_difference'],
                                abs(row['decision_score'] - historical['decision_score']))
        assert row['historical_score_match'] == evaluation.close(row['decision_score'], historical['decision_score'])
    assert report['overall']['historical_prediction_matches'] == sum(r['historical_prediction_match'] for r in report['cases'])
    assert report['overall']['historical_score_matches_atol'] == sum(r['historical_score_match'] for r in report['cases'])
    assert any('descriptive' in text for text in report['limitations'])


def test_report_privacy_and_json(report, tmp_path):
    forbidden = {'entity', 'evidence', 'src_ip', 'username', 'events', 'raw'}

    def walk(value):
        if isinstance(value, dict):
            assert not forbidden.intersection(value)
            for item in value.values():
                walk(item)
        elif isinstance(value, list):
            for item in value:
                walk(item)

    walk(report['cases'])
    json.dumps(report, allow_nan=False)
    first, second = tmp_path / 'first.json', tmp_path / 'second.json'
    evaluation.write_report(report, first)
    evaluation.write_report(report, second)
    assert first.read_bytes() == second.read_bytes()
    assert json.loads(first.read_bytes()) == report


@pytest.mark.parametrize('vector', [[0, 0, 1, 0, 0], [100, 1, 0, 1, 0], [2, 0, 0, 0, 1]])
def test_valid_vector(vector):
    assert evaluation.valid(np.array(vector, dtype=float))


@pytest.mark.parametrize('vector', [[-1, 0, 1, 0, 0], [101, 0, 1, 0, 0],
                                    [1.5, 0, 1, 0, 0], [2, 2, 1, 0, 0],
                                    [2, 0, 1, 1, 0], [2, 0, 0, 0, 0],
                                    [float('nan'), 0, 1, 0, 0], [2, 0, 1, 0]])
def test_invalid_vector(vector):
    assert not evaluation.valid(np.array(vector, dtype=float))


def test_vector_feature_order():
    fields = dict(reversed(list(zip(evaluation.NAMES, [2, 0, 1, 0, 0]))))
    assert np.array_equal(evaluation.vector(fields), evaluation.REFERENCE)
    fields.pop('rule_ot')
    with pytest.raises(ValueError, match='unexpected explanation features'):
        evaluation.vector(fields)


def test_empty_and_unavailable_summary():
    assert evaluation.summary([])['coverage'] is None
    result = evaluation.summary([{'status': 'unavailable', 'reason': 'invalid',
                                  'failed_checks': ['coverage'], 'contrasts': []}])
    assert result['coverage'] == 0
    assert result['unavailable_by_reason'] == {'invalid': 1}
    assert result['failed_checks'] == {'coverage': 1}
    assert result['cases_without_failed_checks'] == result['contrasts'] == 0


@pytest.mark.parametrize('target, message', [('dataset', 'frozen dataset hash mismatch'),
                                             ('baseline', 'historical baseline hash mismatch')])
def test_tampered_input_rejected(tmp_path, target, message):
    source = DATASET if target == 'dataset' else BASELINE
    modified = tmp_path / source.name
    modified.write_bytes(source.read_bytes() + b'\n')
    with pytest.raises(ValueError, match=message):
        evaluation.generate_report(modified if target == 'dataset' else DATASET,
                                   modified if target == 'baseline' else BASELINE)


def test_model_hash_mismatch(monkeypatch):
    monkeypatch.setattr(evaluation, 'MODEL_HASH', '0' * 64)
    with pytest.raises(ValueError, match='reference model hash mismatch'):
        evaluation.generate_report(DATASET, BASELINE)


@pytest.mark.parametrize('commit', ['abc', 'G' * 40, 'a' * 41])
def test_invalid_commit_rejected(commit):
    with pytest.raises(ValueError, match='invalid full Git SHA'):
        evaluation.generate_report(DATASET, BASELINE, commit=commit)


def cli_args(monkeypatch, output):
    monkeypatch.setattr(sys, 'argv', ['xai_evaluation', '--dataset', str(DATASET),
                                     '--baseline', str(BASELINE), '--output', str(output),
                                     '--commit', COMMIT])


@pytest.mark.parametrize('target', ['dataset', 'baseline', 'model', 'xai', 'evaluator'])
def test_cli_protects_inputs(monkeypatch, target):
    paths = {'dataset': DATASET, 'baseline': BASELINE,
             'model': Path(evaluation.anomaly.__file__), 'xai': Path(evaluation.xai.__file__),
             'evaluator': Path(evaluation.__file__)}
    output = paths[target]
    before = evaluation.digest(output)
    cli_args(monkeypatch, output)
    with pytest.raises(ValueError, match='output must not overwrite protected input'):
        evaluation.main()
    assert evaluation.digest(output) == before


def test_cli_existing_output(monkeypatch, tmp_path):
    output = tmp_path / 'report.json'
    output.write_text('keep this', encoding='utf-8')
    cli_args(monkeypatch, output)
    with pytest.raises(ValueError, match='output already exists'):
        evaluation.main()
    assert output.read_text(encoding='utf-8') == 'keep this'


@pytest.mark.parametrize('passed', [True, False])
def test_cli_status_and_report(monkeypatch, tmp_path, passed):
    output = tmp_path / 'report.json'

    def stub(dataset, baseline, *, commit):
        assert dataset == DATASET and baseline == BASELINE and commit == COMMIT
        return {'passed': passed}

    monkeypatch.setattr(evaluation, 'generate_report', stub)
    cli_args(monkeypatch, output)
    if passed:
        evaluation.main()
    else:
        with pytest.raises(SystemExit) as exc:
            evaluation.main()
        assert exc.value.code == 1
    assert json.loads(output.read_bytes()) == {'passed': passed}
