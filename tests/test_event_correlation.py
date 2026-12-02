
"""Regression tests for recurring authentication events."""

from datetime import datetime, timedelta, timezone

from src.engine import detect


BASE = datetime(2026, 12, 2, 9, 0, tzinfo=timezone.utc)


def make_events(minutes, ip="192.0.2.10", distinct=False):
    return [
        {
            "timestamp": (
                BASE + timedelta(minutes=minute)
            ).isoformat(),
            "event_type": "login_failed",
            "src_ip": ip,
            "username": f"user-{i}" if distinct else "test-user",
            "asset": "test-server"
        }
        for i, minute in enumerate(minutes)
    ]


def by_rule(alerts, rule_id):
    return [
        a for a in alerts if a["rule_id"] == rule_id
    ]


def test_continuous_activity_generates_one_alert():
    events = make_events(range(10))
    alerts = by_rule(detect(events), "CSAI-001")

    assert len(alerts) == 1


def test_independent_occurrences_generate_two_alerts():
    events = make_events(
        [0, 1, 2, 3, 4, 15, 16, 17, 18, 19]
    )
    alerts = by_rule(detect(events), "CSAI-001")

    assert len(alerts) == 2
    assert alerts[0]["id"] != alerts[1]["id"]


def test_activity_below_threshold():
    events = make_events([0, 1, 2, 3])
    alerts = by_rule(detect(events), "CSAI-001")

    assert len(alerts) == 0


def test_recurring_password_spraying():
    events = make_events(
        [0, 1, 2, 3, 15, 16, 17, 18],
        distinct=True
    )
    alerts = by_rule(detect(events), "CSAI-002")

    assert len(alerts) == 2


def test_independent_ip_addresses():
    events = make_events(range(5), "192.0.2.10")
    events += make_events(range(5), "192.0.2.20")

    alerts = by_rule(detect(events), "CSAI-001")

    assert len(alerts) == 2
    assert alerts[0]["id"] != alerts[1]["id"]


def test_inactivity_equal_to_window():
    events = make_events(
        [0, 1, 2, 3, 4, 14, 15, 16, 17, 18]
    )
    alerts = by_rule(detect(events), "CSAI-001")

    assert len(alerts) == 1
