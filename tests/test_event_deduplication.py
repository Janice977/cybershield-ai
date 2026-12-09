
"""Regression tests for safe event deduplication."""

from src.engine import normalize, detect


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


def test_duplicate_events_are_removed():
    event = make_event()
    events = [event.copy() for _ in range(5)]

    assert len(normalize(events)) == 1


def test_distinct_event_ids_are_preserved():
    events = [
        make_event("evt-001"),
        make_event("evt-002")
    ]

    assert len(normalize(events)) == 2


def test_events_without_id_are_preserved():
    event = make_event()
    event.pop("event_id")

    events = [event.copy(), event.copy()]

    assert len(normalize(events)) == 2


def test_different_sources_are_preserved():
    first = make_event()
    second = make_event()
    second["source"] = "another-collector"

    assert len(normalize([first, second])) == 2


def test_conflicting_evidence_is_preserved():
    first = make_event()
    second = make_event()
    second["username"] = "another-user"

    assert len(normalize([first, second])) == 2


def test_duplicates_do_not_trigger_brute_force():
    event = make_event()
    events = [event.copy() for _ in range(5)]

    alerts = detect(events)

    assert not any(
        a["rule_id"] == "CSAI-001"
        for a in alerts
    )
