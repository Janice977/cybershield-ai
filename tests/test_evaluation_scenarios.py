
"""Tests for reproducible synthetic detection evaluation."""

import json
from collections import Counter
from pathlib import Path

import pytest

from src import evaluation
from src.engine import RULES, normalize


DATASET = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "evaluation_scenarios.json"
)


@pytest.fixture
def dataset():
    return json.loads(DATASET.read_text(encoding="utf-8"))


def test_dataset_metadata(dataset):
    assert dataset["schema_version"] == "1.0"
    assert dataset["dataset_version"] == "1.0.0"
    assert dataset["synthetic"] is True
    assert dataset["evaluation_unit"] == "scenario_target_rule"

    assert dataset["parameters"] == {
        "window_minutes": 10,
        "fail_threshold": 5,
        "spray_accounts": 4
    }


def test_dataset_contains_16_scenarios(dataset):
    assert len(dataset["scenarios"]) == 16


def test_scenario_identifiers_are_unique(dataset):
    identifiers = [
        scenario["id"]
        for scenario in dataset["scenarios"]
    ]

    assert all(
        isinstance(value, str) and value.strip()
        for value in identifiers
    )

    assert len(identifiers) == len(set(identifiers))


def test_all_detection_rules_are_covered(dataset):
    counts = Counter(
        scenario["rule_id"]
        for scenario in dataset["scenarios"]
    )

    assert set(counts) == set(RULES)

    assert all(
        count == 4
        for count in counts.values()
    )


def test_reference_labels_are_balanced(dataset):
    scenarios = dataset["scenarios"]

    assert all(
        isinstance(scenario["expected_positive"], bool)
        for scenario in scenarios
    )

    for rule_id in RULES:
        labels = Counter(
            scenario["expected_positive"]
            for scenario in scenarios
            if scenario["rule_id"] == rule_id
        )

        assert labels[True] == 2
        assert labels[False] == 2


def test_scenario_events_are_valid(dataset):
    for scenario in dataset["scenarios"]:
        events = scenario["events"]
        stats = {}

        assert isinstance(events, list)
        assert events

        normalized = normalize(events, stats=stats)

        assert len(normalized) == len(events)
        assert stats["invalid"] == 0
        assert stats["duplicates"] == 0

        assert all(
            event["event_type"]
            for event in normalized
        )


def test_evaluation_produces_one_result_per_scenario(dataset):
    report = evaluation.evaluate_scenarios(dataset)

    results = report["scenarios"]

    assert len(results) == 16

    expected_ids = {
        scenario["id"]
        for scenario in dataset["scenarios"]
    }

    assert {
        result["id"]
        for result in results
    } == expected_ids

    references = {
        scenario["id"]: scenario
        for scenario in dataset["scenarios"]
    }

    for result in results:
        reference = references[result["id"]]

        assert result["rule_id"] == reference["rule_id"]

        assert (
            result["expected_positive"]
            is reference["expected_positive"]
        )

        assert isinstance(
            result["predicted_positive"], bool
        )

        expected = result["expected_positive"]
        predicted = result["predicted_positive"]

        if expected and predicted:
            outcome = "TP"
        elif not expected and predicted:
            outcome = "FP"
        elif not expected and not predicted:
            outcome = "TN"
        else:
            outcome = "FN"

        assert result["outcome"] == outcome


def test_evaluation_metrics_are_consistent(dataset):
    report = evaluation.evaluate_scenarios(dataset)

    overall = report["overall"]
    per_rule = report["per_rule"]
    results = report["scenarios"]

    assert set(per_rule) == set(RULES)

    outcomes = Counter(
        result["outcome"]
        for result in results
    )

    for key in ("tp", "fp", "tn", "fn"):
        assert overall[key] == outcomes[key.upper()]

        assert overall[key] == sum(
            metrics[key]
            for metrics in per_rule.values()
        )

    assert sum(
        overall[key]
        for key in ("tp", "fp", "tn", "fn")
    ) == 16

    for rule_id, metrics in per_rule.items():
        rule_outcomes = Counter(
            result["outcome"]
            for result in results
            if result["rule_id"] == rule_id
        )

        for key in ("tp", "fp", "tn", "fn"):
            assert metrics[key] == rule_outcomes[key.upper()]

        assert sum(
            metrics[key]
            for key in ("tp", "fp", "tn", "fn")
        ) == 4

    for key in (
        "precision",
        "recall",
        "f1_score",
        "accuracy",
        "fpr",
        "fnr"
    ):
        value = overall[key]

        assert value is None or 0 <= value <= 1
