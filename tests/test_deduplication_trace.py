
"""Tests for transparent event deduplication accounting."""

import json

from src import engine


def make_event(event_id="evt-001"):
    return {
        "timestamp": "2026-12-09T12:00:00+00:00",
        "event_type": "login_failed",
        "src_ip": "192.0.2.10",
        "username": "test-user",
        "asset": "test-server",
        "source": "test-collector",
        "event_id": event_id
    }


def capture_trace(tmp_path, monkeypatch, rows):
    steps = []

    def record(trace, step, detail):
        steps.append((step, detail))

    monkeypatch.setattr(engine, "record_step", record)

    path = tmp_path / "events.json"
    path.write_text(json.dumps(rows), encoding="utf-8")

    events = engine.read_events(path, trace=[])

    return events, dict(steps)


def test_trace_distinguishes_duplicates_and_invalid(
    tmp_path, monkeypatch
):
    event = make_event()

    rows = [
        event,
        event.copy(),
        make_event("evt-002"),
        {"timestamp": "invalid"}
    ]

    events, steps = capture_trace(
        tmp_path, monkeypatch, rows
    )

    assert len(events) == 2
    assert "4 registro(s)" in steps["Leitura"]
    assert "2 evento(s) válido(s)" in steps["Validação"]
    assert "1 inválido(s)" in steps["Validação"]
    assert "1 duplicado(s)" in steps["Validação"]


def test_trace_without_duplicates(
    tmp_path, monkeypatch
):
    rows = [
        make_event("evt-001"),
        make_event("evt-002")
    ]

    events, steps = capture_trace(
        tmp_path, monkeypatch, rows
    )

    assert len(events) == 2
    assert "0 inválido(s)" in steps["Validação"]
    assert "0 duplicado(s)" in steps["Validação"]


def test_trace_does_not_expose_event_details(
    tmp_path, monkeypatch
):
    event = make_event()

    _, steps = capture_trace(
        tmp_path, monkeypatch,
        [event, event.copy()]
    )

    details = " ".join(steps.values())

    for value in (
        "192.0.2.10",
        "test-user",
        "test-server",
        "test-collector",
        "evt-001"
    ):
        assert value not in details
