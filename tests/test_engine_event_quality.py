"""Regression checks for the opt-in raw telemetry quality integration.

Reference digests were computed from the pre-integration engine copy
(SHA-256 8b4b90abc1ca9b12ccd61e8acf2920e1f1747422d53bef3c2ffd73beb8893002).
Only historical and development fixtures are used; no reserved inputs.
CSAI-002 review intentionally changes RD-024 only. The original development
reference is retained below; all other 79 snapshots retain their own digest.
"""
from copy import deepcopy
import csv
import hashlib
import json
from pathlib import Path

import pytest

from src import engine
from src.event_quality import assess_event_quality


DATA = Path(__file__).resolve().parents[1] / "data"
ORIGINAL_DEVELOPMENT_DIGEST = "c6385a20d8ffbe87b73aada743c3bd6f9f1a02090703af28873ce881741b2d4f"
UNCHANGED_DEVELOPMENT_DIGEST = "bb4634cb9dcd0e2ed238430d6fe58649ad5399b08bb0b506110cab780e376cf5"
FIXTURES = [
    ("evaluation_scenarios.json", 16,
     "5a683f57ad84dc4c5ed4fb66a6f66c32147909562f4ae2bfb47730e02fe249af"),
    ("rule_improvement_development_v1.0.0.json", 80,
     "acb7afe585216b6da5da9533fce9b1ac2e65a6bf3c81df95269ff3929a8d66f4"),
]
TS = "2026-12-17T12:00:00Z"


def row(**changes):
    return {"timestamp": TS, "event_type": "login_failed",
            "src_ip": "192.0.2.1", "username": "synthetic-user",
            "source": "synthetic-source", "event_id": "synthetic-id", **changes}


def snapshot(scenario, parameters, diagnostics=None):
    stats = {}
    events = engine.normalize(scenario["events"], stats, diagnostics=diagnostics)
    alerts = engine.detect(events, **parameters)
    return {"id": scenario["id"], "events": events, "stats": stats,
            "alerts": alerts, "triage": [engine.triage(a) for a in alerts]}


def digest(value):
    payload = json.dumps(value, sort_keys=True, ensure_ascii=True,
                         separators=(",", ":"), default=lambda x: x.isoformat())
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


@pytest.mark.parametrize("filename,count,reference", FIXTURES)
def test_reference_regression(filename, count, reference):
    dataset = json.loads((DATA / filename).read_text(encoding="utf-8"))
    assert len(dataset["scenarios"]) == count
    plain_results, quality_results = [], []
    for scenario in dataset["scenarios"]:
        original = deepcopy(scenario["events"])
        diagnostics = []
        plain = snapshot(scenario, dataset["parameters"])
        quality = snapshot(scenario, dataset["parameters"], diagnostics)
        assert plain == quality, scenario["id"]
        assert diagnostics == assess_event_quality(original), scenario["id"]
        assert scenario["events"] == original
        assert engine.export_report(plain["alerts"]) == engine.export_report(quality["alerts"])
        assert set(quality["stats"]) == {"valid", "invalid", "duplicates"}
        plain_results.append(plain)
        quality_results.append(quality)
    assert digest(plain_results) == reference
    assert digest(quality_results) == reference
    if filename == "rule_improvement_development_v1.0.0.json":
        assert reference != ORIGINAL_DEVELOPMENT_DIGEST
        unchanged = [r for r in plain_results if r["id"] != "RD-024"]
        assert len(unchanged) == 79
        assert digest(unchanged) == UNCHANGED_DEVELOPMENT_DIGEST
        changed = next(r for r in plain_results if r["id"] == "RD-024")
        assert not changed["alerts"]
        assert not changed["triage"]


def test_opt_in_only(monkeypatch):
    def forbidden(_):
        pytest.fail("diagnostics must not run by default")
    monkeypatch.setattr(engine, "assess_event_quality", forbidden)
    assert len(engine.normalize([row()])) == 1
    assert len(engine.normalize([row()], diagnostics=None)) == 1


def test_append_once_and_preserve_existing_entries(monkeypatch):
    calls = []
    def spy(rows):
        calls.append(rows)
        return assess_event_quality(rows)
    monkeypatch.setattr(engine, "assess_event_quality", spy)
    rows = [row(username=None), row(username=None), None]
    existing = {"prior": True}
    diagnostics = [existing]
    stats = {}
    events = engine.normalize(rows, stats, diagnostics=diagnostics)
    assert calls == [rows]
    assert diagnostics == [existing] + assess_event_quality(rows)
    assert stats == {"valid": 1, "invalid": 1, "duplicates": 1}
    assert len(events) == 1


def test_one_shot_iterable_and_raw_order():
    rows = [row(timestamp="2026-12-17T12:01:00Z"), row(event_id="other")]
    diagnostics = []
    assert engine.normalize(iter(rows), diagnostics=diagnostics) == engine.normalize(rows)
    assert diagnostics == assess_event_quality(rows)
    assert any(d["code"] == "OUT_OF_ORDER" for d in diagnostics)


def test_empty_input():
    diagnostics = []
    stats = {}
    assert engine.normalize([], stats, diagnostics=diagnostics) == []
    assert diagnostics == []
    assert stats == {"valid": 0, "invalid": 0, "duplicates": 0}


@pytest.mark.parametrize("bad", [(), {}, "", 0])
def test_invalid_diagnostics_container(bad):
    with pytest.raises(TypeError, match="diagnostics"):
        engine.normalize([row()], diagnostics=bad)


def test_keyword_only_compatibility():
    with pytest.raises(TypeError):
        engine.normalize([], {}, [])
    with pytest.raises(TypeError):
        engine.read_events("unused.json", None, [])


@pytest.mark.parametrize("suffix", ["json", "csv"])
def test_read_events_integration(tmp_path, monkeypatch, suffix):
    rows = [row(username=""), row(username="")]
    path = tmp_path / f"events.{suffix}"
    if suffix == "json":
        path.write_text(json.dumps(rows), encoding="utf-8")
    else:
        with path.open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    calls = []
    def spy(records):
        calls.append(records)
        return assess_event_quality(records)
    monkeypatch.setattr(engine, "assess_event_quality", spy)
    traces = []
    monkeypatch.setattr(engine, "record_step", lambda trace, name, detail: traces.append((name, detail)))
    plain = engine.read_events(path)
    reference_trace = traces[:]
    traces.clear()
    assert not calls
    diagnostics = []
    actual = engine.read_events(path, diagnostics=diagnostics)
    assert len(calls) == 1
    assert actual == plain
    assert diagnostics == assess_event_quality(rows)
    assert traces == reference_trace
    assert len(actual) == 1


@pytest.mark.parametrize("case", ["size", "count", "object", "extension"])
def test_read_limits_unchanged(tmp_path, monkeypatch, case):
    path = tmp_path / ("events.txt" if case == "extension" else "events.json")
    if case == "size":
        path.write_bytes(b" " * 5_000_001)
        message = "5 MB"
    elif case == "count":
        path.write_text(json.dumps([None] * 20001), encoding="utf-8")
        message = "20.000"
    elif case == "object":
        path.write_text("{}", encoding="utf-8")
        message = "20.000"
    else:
        path.write_text("[]", encoding="utf-8")
        message = "Formato"
    monkeypatch.setattr(engine, "assess_event_quality", lambda _: pytest.fail("invalid input assessed"))
    diagnostics = []
    with pytest.raises(ValueError, match=message):
        engine.read_events(path, diagnostics=diagnostics)
    assert diagnostics == []


def test_identity_permutation_does_not_change_alerts_or_diagnostics():
    rows = [row(event_id=f"e{i}") for i in range(5)]
    rows += [deepcopy(rows[0])]
    renamed = [{**r, "source": "other-source", "event_id": "renamed-" + r["event_id"]} for r in rows]
    a, b = [], []
    first = engine.normalize(rows, diagnostics=a)
    second = engine.normalize(renamed, diagnostics=b)
    assert first == second
    assert engine.detect(first) == engine.detect(second)
    assert a == b
    assert any(d["code"] == "EXACT_DUPLICATE" for d in a)
