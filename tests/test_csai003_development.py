"""CSAI-003 development regression tests; never load reserved datasets."""
from copy import deepcopy
from datetime import datetime
import json
from pathlib import Path

import pytest

from src import engine


DATA = Path(__file__).resolve().parents[1] / "data"
DEVELOPMENT = json.loads(
    (DATA / "rule_improvement_development_v1.0.0.json").read_text(encoding="utf-8")
)
SCENARIOS = {s["id"]: s for s in DEVELOPMENT["scenarios"]
             if s["rule_id"] == "CSAI-003"}
# Expected observed alerts, not the ground-truth label. Preserve documented errors.
OBSERVED = {"RD-049", "RD-050", "RD-051", "RD-052", "RD-053", "RD-054",
            "RD-056", "RD-057", "RD-058", "RD-060"}
QUALITY = {
    **{f"RD-{i:03d}": ("OT_AUTH_UNKNOWN", "authorized", "record")
       for i in range(41, 49)},
    **{f"RD-{i:03d}": ("OT_AUTH_CONFLICT", "authorized", "identity_group")
       for i in range(49, 53)},
    **{f"RD-{i:03d}": ("EXACT_DUPLICATE", "event_id", "record")
       for i in range(53, 57)},
    **{f"RD-{i:03d}": ("MISSING_FIELD", "asset", "record")
       for i in range(57, 61)},
}
PAIRS = [("RD-041", "RD-043"), ("RD-042", "RD-044"),
         ("RD-045", "RD-047"), ("RD-046", "RD-048"),
         ("RD-049", "RD-051"), ("RD-050", "RD-052"),
         ("RD-053", "RD-056"), ("RD-058", "RD-060")]
TS = "2026-12-17T12:00:00Z"


def ot_alerts(alerts):
    return [a for a in alerts if a["rule_id"] == "CSAI-003"]


def evaluate(scenario_id):
    raw = deepcopy(SCENARIOS[scenario_id]["events"])
    stats, diagnostics = {}, []
    normalized = engine.normalize(raw, stats, diagnostics=diagnostics)
    alerts = engine.detect(normalized, **DEVELOPMENT["parameters"])
    assert raw == SCENARIOS[scenario_id]["events"]
    assert engine.normalize(raw) == normalized
    return normalized, ot_alerts(alerts), diagnostics, stats


def diagnostic_present(diagnostics, code, field, unit):
    return any(d["code"] == code and d["field"] == field
               and d["unit"] == unit and d["count"] == 1
               and d["requires_human_review"] is True for d in diagnostics)


@pytest.mark.parametrize("scenario_id", sorted(QUALITY))
def test_observed_outcome_and_quality(scenario_id):
    _, alerts, diagnostics, _ = evaluate(scenario_id)
    assert bool(alerts) == (scenario_id in OBSERVED)
    assert diagnostic_present(diagnostics, *QUALITY[scenario_id])
    assert all(a["confidence"] == "heurística: requer validação humana"
               and a["severity"] == "high" for a in alerts)
    assert all("NÃO alterar remotamente" in a["recommendation"] for a in alerts)


def raw_shape(rows):
    """Preserve field presence, values, timing, identity equality and row order.

    Ignore only absolute time and consistent renaming of nonblank identifiers.
    This is a structural comparison, not statistical independence.
    """
    names = {k: {} for k in ("asset", "source", "event_id")}
    anchor = datetime.fromisoformat(rows[0]["timestamp"].replace("Z", "+00:00"))
    shape = []
    for row in rows:
        item = deepcopy(row)
        time = datetime.fromisoformat(row["timestamp"].replace("Z", "+00:00"))
        item["timestamp"] = (time - anchor).total_seconds()
        for field, mapping in names.items():
            value = item.get(field)
            if isinstance(value, str) and value.strip():
                item[field] = mapping.setdefault(value, len(mapping))
        shape.append(item)
    return shape


@pytest.mark.parametrize("positive,negative", PAIRS)
def test_equivalent_evidence_cannot_resolve_ground_truth(positive, negative):
    assert SCENARIOS[positive]["expected_positive"] is True
    assert SCENARIOS[negative]["expected_positive"] is False
    assert raw_shape(SCENARIOS[positive]["events"]) == raw_shape(SCENARIOS[negative]["events"])
    _, left, ld, ls = evaluate(positive)
    _, right, rd, rs = evaluate(negative)
    assert bool(left) == bool(right)
    assert ld == rd
    assert ls == rs


@pytest.mark.parametrize("authorization,expected_alert,unknown", [
    (False, True, False), ("false", True, False), (" FALSE ", True, False),
    (True, False, False), ("true", False, False), (" TRUE ", False, False),
    (None, False, True), ("", False, True), (" \t", False, True),
    ("unverified", False, True), (0, False, True), (1, False, True),
    ([], False, True), ({}, False, True),
])
def test_authorization_states(authorization, expected_alert, unknown):
    rows = [{"timestamp": TS, "event_type": "ot_setpoint_change",
             "asset": "synthetic-asset", "value": "synthetic-change",
             "authorized": authorization}]
    diagnostics = []
    events = engine.normalize(rows, diagnostics=diagnostics)
    assert bool(ot_alerts(engine.detect(events))) is expected_alert
    assert diagnostic_present(diagnostics, "OT_AUTH_UNKNOWN", "authorized", "record") is unknown


def test_missing_authorization_is_unknown_not_a_security_alert():
    rows = [{"timestamp": TS, "event_type": "ot_setpoint_change",
             "asset": "synthetic-asset", "value": "synthetic-change"}]
    diagnostics = []
    assert not ot_alerts(engine.detect(engine.normalize(rows, diagnostics=diagnostics)))
    assert diagnostic_present(diagnostics, "OT_AUTH_UNKNOWN", "authorized", "record")


@pytest.mark.parametrize("scenario_id", ["RD-049", "RD-050", "RD-051", "RD-052"])
def test_conflict_preserves_both_observations(scenario_id):
    events, alerts, diagnostics, stats = evaluate(scenario_id)
    assert sorted(e["authorized"] for e in events) == ["false", "true"]
    assert stats == {"valid": 2, "invalid": 0, "duplicates": 0}
    assert len(alerts) == 1
    assert diagnostic_present(diagnostics, "CONFLICTING_EVENT_ID", "event_id", "identity_group")
    assert diagnostic_present(diagnostics, "OT_AUTH_CONFLICT", "authorized", "identity_group")


def test_different_sources_are_not_the_same_identity():
    base = {"timestamp": TS, "event_type": "ot_setpoint_change",
            "asset": "synthetic-asset", "value": "synthetic-change", "event_id": "id-1"}
    rows = [{**base, "source": "collector-a", "authorized": False},
            {**base, "source": "collector-b", "authorized": True}]
    diagnostics = []
    events = engine.normalize(rows, diagnostics=diagnostics)
    assert len(events) == 2 and len(ot_alerts(engine.detect(events))) == 1
    assert not any(d["code"] in {"OT_AUTH_CONFLICT", "CONFLICTING_EVENT_ID"} for d in diagnostics)


@pytest.mark.parametrize("scenario_id,count", [("RD-053", 1), ("RD-054", 2),
                                                ("RD-055", 0), ("RD-056", 1)])
def test_replay_is_removed_without_suppressing_distinct_changes(scenario_id, count):
    _, alerts, diagnostics, stats = evaluate(scenario_id)
    assert stats == {"valid": 2, "invalid": 0, "duplicates": 1}
    assert len(alerts) == count
    assert diagnostic_present(diagnostics, "EXACT_DUPLICATE", "event_id", "record")


def test_development_partition_and_observed_confusion():
    assert set(SCENARIOS) == set(QUALITY)
    positives = {s["id"] for s in SCENARIOS.values() if s["expected_positive"] is True}
    negatives = {s["id"] for s in SCENARIOS.values() if s["expected_positive"] is False}
    assert len(positives) == len(negatives) == 10
    actual = {sid for sid in SCENARIOS if evaluate(sid)[1]}
    assert actual == OBSERVED
    assert (len(actual & positives), len(negatives - actual),
            len(actual & negatives), len(positives - actual)) == (6, 6, 4, 4)
