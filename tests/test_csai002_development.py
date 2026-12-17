"""CSAI-002 development regression tests; no reserved scenarios."""
from copy import deepcopy
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path

import pytest

from src import engine

DATA = Path(__file__).resolve().parents[1] / "data"
DEVELOPMENT = json.loads(
    (DATA / "rule_improvement_development_v1.0.0.json").read_text(encoding="utf-8")
)
SCENARIOS = {s["id"]: s for s in DEVELOPMENT["scenarios"]
             if s["rule_id"] == "CSAI-002"}
POSITIVE = [s["id"] for s in SCENARIOS.values() if s["expected_positive"] is True]
NEGATIVE = [s["id"] for s in SCENARIOS.values() if s["expected_positive"] is False]
AMBIGUOUS = {"RD-035", "RD-036"}


def evaluate(scenario_id):
    raw = deepcopy(SCENARIOS[scenario_id]["events"])
    diagnostics = []
    normalized = engine.normalize(raw, diagnostics=diagnostics)
    alerts = engine.detect(normalized, **DEVELOPMENT["parameters"])
    assert raw == SCENARIOS[scenario_id]["events"]
    return normalized, alerts, diagnostics


def spray(alerts):
    return [a for a in alerts if a["rule_id"] == "CSAI-002"]


@pytest.mark.parametrize("scenario_id", POSITIVE)
def test_preserve_observed_positive(scenario_id):
    _, alerts, _ = evaluate(scenario_id)
    assert spray(alerts)
    assert all(a["confidence"] == "heurística: requer validação humana"
               for a in spray(alerts))


@pytest.mark.parametrize("scenario_id", NEGATIVE)
def test_negative_outcomes_and_documented_ambiguity(scenario_id):
    _, alerts, _ = evaluate(scenario_id)
    assert bool(spray(alerts)) == (scenario_id in AMBIGUOUS)


def authentication_shape(events):
    origins, users = {}, {}
    anchor = events[0]["timestamp"]
    return [((e["timestamp"] - anchor).total_seconds(), e["event_type"],
             origins.setdefault(e["src_ip"], len(origins)),
             users.setdefault(e["username"], len(users))) for e in events]


@pytest.mark.parametrize("positive,negative", [("RD-033", "RD-035"),
                                                ("RD-034", "RD-036")])
def test_shared_origin_cannot_establish_intent(positive, negative):
    left, la, _ = evaluate(positive)
    right, ra, _ = evaluate(negative)
    assert authentication_shape(left) == authentication_shape(right)
    assert spray(la) and spray(ra)


@pytest.mark.parametrize("scenario_id,expected", [("RD-022", True),
                                                  ("RD-024", False)])
def test_blank_account_quality_independent_of_alert(scenario_id, expected):
    normalized, alerts, diagnostics = evaluate(scenario_id)
    assert any(e["username"] and not e["username"].strip() for e in normalized)
    assert bool(spray(alerts)) == expected
    assert any(d["code"] == "MISSING_FIELD" and d["field"] == "username"
               and d["requires_human_review"] is True for d in diagnostics)


def synthetic_rows(accounts):
    anchor = datetime(2026, 12, 17, tzinfo=timezone.utc)
    return [{"timestamp": (anchor + timedelta(seconds=i)).isoformat(),
             "event_type": "login_failed", "src_ip": "192.0.2.1",
             "username": name, "source": "synthetic", "event_id": str(i)}
            for i, name in enumerate(accounts)]


@pytest.mark.parametrize("blank", ["", " ", "\t", "\r\n", "\u00a0"])
def test_whitespace_does_not_count_as_distinct_account(blank):
    rows = synthetic_rows(["a", "b", "c", blank])
    diagnostics = []
    assert not spray(engine.detect(engine.normalize(rows, diagnostics=diagnostics)))
    assert any(d["code"] == "MISSING_FIELD" and d["field"] == "username"
               for d in diagnostics)


def test_nonblank_account_names_not_collapsed_or_rewritten():
    rows = synthetic_rows(["a", " a", "b", "c"])
    normalized = engine.normalize(rows)
    assert [e["username"] for e in normalized] == ["a", " a", "b", "c"]
    assert spray(engine.detect(normalized))


def test_blank_evidence_retained_and_brute_force_unchanged():
    rows = synthetic_rows(["a", "b", "c", " ", "d"])
    normalized = engine.normalize(rows)
    alerts = engine.detect(normalized)
    assert len(spray(alerts)) == 1
    assert spray(alerts)[0]["evidence_count"] == 5
    assert any(e["username"] == " " for e in spray(alerts)[0]["evidence"])
    assert any(a["rule_id"] == "CSAI-001" for a in alerts)


def test_development_count():
    assert len(SCENARIOS) == 20
    assert len(POSITIVE) == len(NEGATIVE) == 10
