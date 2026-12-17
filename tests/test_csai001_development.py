"""Conservative CSAI-001 regression guards and development quality annotation checks.

These are synthetic development checks, not a held-out efficacy evaluation.
Scenario identifiers and labels are used only by tests, never by detection.
"""
from copy import deepcopy
import json
from pathlib import Path

import pytest

from src import engine


DATA = Path(__file__).resolve().parents[1] / "data"
DEVELOPMENT = json.loads(
    (DATA / "rule_improvement_development_v1.0.0.json").read_text(encoding="utf-8")
)
SCENARIOS = {s["id"]: s for s in DEVELOPMENT["scenarios"]}
POSITIVE_BF = [s["id"] for s in SCENARIOS.values()
               if s["rule_id"] == "CSAI-001" and s["expected_positive"] is True]

# Explicit annotation-to-diagnostic mapping, per implementation contract section 6.
QUALITY_MAPPING = {
    "exact_duplicate": ("EXACT_DUPLICATE", "event_id"),
    "conflicting_event_id": ("CONFLICTING_EVENT_ID", "event_id"),
    "out_of_order": ("OUT_OF_ORDER", "timestamp"),
    "invalid_timestamp": ("INVALID_TIMESTAMP", "timestamp"),
    "missing_username": ("MISSING_FIELD", "username"),
    "blank_username": ("MISSING_FIELD", "username"),
    "missing_src_ip": ("MISSING_FIELD", "src_ip"),
    "missing_asset": ("MISSING_FIELD", "asset"),
    "blank_asset": ("MISSING_FIELD", "asset"),
    "conflicting_authorized": ("OT_AUTH_CONFLICT", "authorized"),
    "missing_authorized": ("OT_AUTH_UNKNOWN", "authorized"),
    "blank_authorized": ("OT_AUTH_UNKNOWN", "authorized"),
    "invalid_authorized": ("OT_AUTH_UNKNOWN", "authorized"),
    "null_authorized": ("OT_AUTH_UNKNOWN", "authorized"),
}


def evaluate(scenario_id):
    raw = deepcopy(SCENARIOS[scenario_id]["events"])
    diagnostics = []
    normalized = engine.normalize(raw, diagnostics=diagnostics)
    alerts = engine.detect(normalized, **DEVELOPMENT["parameters"])
    assert raw == SCENARIOS[scenario_id]["events"]
    return normalized, alerts, diagnostics


def bf_alerts(alerts):
    return [a for a in alerts if a["rule_id"] == "CSAI-001"]


def authentication_shape(events):
    """Compare relative timing/types and entity equality, not entity names."""
    origins, users = {}, {}
    anchor = events[0]["timestamp"]
    return [((e["timestamp"] - anchor).total_seconds(), e["event_type"],
             origins.setdefault(e["src_ip"], len(origins)),
             users.setdefault(e["username"], len(users))) for e in events]


@pytest.mark.parametrize("scenario_id", POSITIVE_BF)
def test_preserve_observed_positive_brute_force_alert(scenario_id):
    _, alerts, _ = evaluate(scenario_id)
    assert bf_alerts(alerts), scenario_id
    assert all(a["confidence"] == "heurística: requer validação humana"
               for a in bf_alerts(alerts))


@pytest.mark.parametrize("positive,negative", [("RD-017", "RD-019"),
                                                ("RD-018", "RD-020")])
def test_success_does_not_resolve_observationally_equivalent_cases(positive, negative):
    assert SCENARIOS[positive]["expected_positive"] is True
    assert SCENARIOS[negative]["expected_positive"] is False
    left, left_alerts, _ = evaluate(positive)
    right, right_alerts, _ = evaluate(negative)
    assert authentication_shape(left) == authentication_shape(right)
    # With the present telemetry contract, successful authentication is not
    # sufficient evidence to suppress either case. These are not benign verdicts.
    assert bf_alerts(left_alerts) and bf_alerts(right_alerts)


@pytest.mark.parametrize("scenario_id", ["RD-005", "RD-007"])
def test_missing_account_is_a_quality_diagnostic_not_a_benign_verdict(scenario_id):
    _, alerts, diagnostics = evaluate(scenario_id)
    assert bf_alerts(alerts)
    assert any(d["code"] == "MISSING_FIELD" and d["field"] == "username"
               and d["requires_human_review"] is True for d in diagnostics)


def test_all_development_quality_annotations_have_matching_diagnostics():
    assert len(SCENARIOS) == 80
    assert len(POSITIVE_BF) == 10
    checked = 0
    for scenario_id, scenario in SCENARIOS.items():
        _, _, diagnostics = evaluate(scenario_id)
        observed = {(d["code"], d["field"]) for d in diagnostics}
        for condition in scenario["quality_conditions"]:
            assert condition in QUALITY_MAPPING, (scenario_id, condition)
            assert QUALITY_MAPPING[condition] in observed, (scenario_id, condition)
            checked += 1
    assert checked == 66
    # Annotations are not exhaustive: additional observed conditions are allowed.
