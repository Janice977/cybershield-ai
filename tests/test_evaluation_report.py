
"""Tests for reproducible evaluation report generation."""

import hashlib
import json
from pathlib import Path

import pytest

from src.evaluation import evaluate_scenarios
from src.version import VERSION


DATASET = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "evaluation_scenarios.json"
)


def test_report_generation(tmp_path):
    from src.evaluation_report import generate_report

    output = tmp_path / "reports" / "evaluation_results.json"

    report = generate_report(DATASET, output)

    assert output.is_file()

    saved = json.loads(
        output.read_text(encoding="utf-8")
    )

    assert saved == report
    assert report["synthetic"] is True
    assert report["scenario_count"] == 16
    assert report["dataset_version"] == "1.0.0"
    assert report["engine_version"] == VERSION
    assert report["report_schema_version"] == "1.0"

    assert report["evaluation_unit"] == (
        "scenario_target_rule"
    )


def test_report_preserves_evaluation_results(tmp_path):
    from src.evaluation_report import generate_report

    dataset = json.loads(
        DATASET.read_text(encoding="utf-8")
    )

    expected = evaluate_scenarios(dataset)

    output = tmp_path / "evaluation_results.json"

    report = generate_report(DATASET, output)

    assert report["overall"] == expected["overall"]
    assert report["per_rule"] == expected["per_rule"]
    assert report["scenarios"] == expected["scenarios"]
    assert report["parameters"] == expected["parameters"]


def test_report_contains_dataset_fingerprint(tmp_path):
    from src.evaluation_report import generate_report

    output = tmp_path / "evaluation_results.json"

    report = generate_report(DATASET, output)

    expected_hash = hashlib.sha256(
        DATASET.read_bytes()
    ).hexdigest()

    assert report["dataset_sha256"] == expected_hash
    assert len(report["dataset_sha256"]) == 64


def test_report_is_reproducible(tmp_path):
    from src.evaluation_report import generate_report

    first = tmp_path / "first.json"
    second = tmp_path / "second.json"

    first_report = generate_report(DATASET, first)
    second_report = generate_report(DATASET, second)

    assert first_report == second_report
    assert first.read_bytes() == second.read_bytes()


def test_invalid_dataset_preserves_existing_report(tmp_path):
    from src.evaluation_report import generate_report

    invalid = tmp_path / "invalid_dataset.json"
    output = tmp_path / "evaluation_results.json"

    invalid.write_text(
        "{}",
        encoding="utf-8"
    )

    original = '{"status": "previous_report"}'

    output.write_text(
        original,
        encoding="utf-8"
    )

    with pytest.raises(ValueError):
        generate_report(invalid, output)

    assert output.read_text(
        encoding="utf-8"
    ) == original
