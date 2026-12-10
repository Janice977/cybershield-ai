
"""Reproducible metrics and synthetic detection evaluation."""

from collections import Counter

from src.engine import RULES, detect, normalize


def _safe_divide(numerator, denominator):
    """Return None when a metric is mathematically undefined."""
    return numerator / denominator if denominator else None


def calculate_metrics(tp, fp, tn, fn):
    """Calculate metrics from non-negative integer confusion matrix counts."""

    counts = {
        "tp": tp,
        "fp": fp,
        "tn": tn,
        "fn": fn
    }

    for name, value in counts.items():
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError(f"{name} must be an integer.")

        if value < 0:
            raise ValueError(f"{name} must be non-negative.")

    total = tp + fp + tn + fn

    return {
        **counts,
        "precision": _safe_divide(tp, tp + fp),
        "recall": _safe_divide(tp, tp + fn),
        "f1_score": _safe_divide(2 * tp, 2 * tp + fp + fn),
        "accuracy": _safe_divide(tp + tn, total),
        "fpr": _safe_divide(fp, fp + tn),
        "fnr": _safe_divide(fn, fn + tp),
    }


def _summarize(results):
    """Calculate metrics from independent scenario outcomes."""

    counts = Counter(
        result["outcome"]
        for result in results
    )

    return calculate_metrics(
        tp=counts["TP"],
        fp=counts["FP"],
        tn=counts["TN"],
        fn=counts["FN"],
    )


def evaluate_scenarios(dataset):
    """Evaluate each synthetic scenario against its target rule."""

    if not isinstance(dataset, dict):
        raise ValueError("Dataset must be an object.")

    if (
        dataset.get("schema_version") != "1.0"
        or dataset.get("synthetic") is not True
        or dataset.get("evaluation_unit") != "scenario_target_rule"
    ):
        raise ValueError("Unsupported evaluation dataset.")

    parameters = dataset.get("parameters")

    required = {
        "window_minutes",
        "fail_threshold",
        "spray_accounts"
    }

    if not isinstance(parameters, dict) or set(parameters) != required:
        raise ValueError("Invalid detection parameters.")

    for value in parameters.values():
        if type(value) is not int or value <= 0:
            raise ValueError(
                "Detection parameters must be positive integers."
            )

    scenarios = dataset.get("scenarios")

    if not isinstance(scenarios, list) or not scenarios:
        raise ValueError("Dataset must contain scenarios.")

    results = []
    seen_ids = set()

    for scenario in scenarios:

        if not isinstance(scenario, dict):
            raise ValueError("Invalid scenario.")

        scenario_id = scenario.get("id")
        rule_id = scenario.get("rule_id")
        expected = scenario.get("expected_positive")
        events = scenario.get("events")

        if (
            not isinstance(scenario_id, str)
            or not scenario_id.strip()
            or scenario_id in seen_ids
        ):
            raise ValueError(
                "Invalid or duplicate scenario identifier."
            )

        if not isinstance(rule_id, str) or rule_id not in RULES:
            raise ValueError("Unknown target rule.")

        if type(expected) is not bool:
            raise ValueError("Reference label must be boolean.")

        if not isinstance(events, list) or not events:
            raise ValueError("Scenario must contain events.")

        seen_ids.add(scenario_id)

        stats = {}

        normalized = normalize(
            events,
            stats=stats
        )

        if stats["invalid"] or not normalized:
            raise ValueError(
                f"Invalid events in scenario {scenario_id}."
            )

        alerts = detect(
            normalized,
            **parameters
        )

        target_count = sum(
            alert["rule_id"] == rule_id
            for alert in alerts
        )

        predicted = target_count > 0

        if expected and predicted:
            outcome = "TP"

        elif not expected and predicted:
            outcome = "FP"

        elif not expected and not predicted:
            outcome = "TN"

        else:
            outcome = "FN"

        results.append({
            "id": scenario_id,
            "rule_id": rule_id,
            "expected_positive": expected,
            "predicted_positive": predicted,
            "outcome": outcome,
            "event_count": len(normalized),
            "duplicate_count": stats["duplicates"],
            "target_alert_count": target_count,
        })

    per_rule = {
        rule_id: _summarize([
            result for result in results
            if result["rule_id"] == rule_id
        ])
        for rule_id in RULES
    }

    return {
        "dataset": dataset.get("dataset"),
        "dataset_version": dataset.get("dataset_version"),
        "synthetic": True,
        "evaluation_unit": "scenario_target_rule",
        "parameters": dict(parameters),
        "scenario_count": len(results),
        "overall": _summarize(results),
        "per_rule": per_rule,
        "scenarios": results,
    }
