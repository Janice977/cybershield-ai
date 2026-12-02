
"""Tests for deterministic CyberShield AI alert identifiers."""

from datetime import datetime, timezone

from src.engine import generate_alert_id, alert


ANCHOR = datetime(2026, 12, 2, 12, 0, tzinfo=timezone.utc)

EVIDENCE = [
    {"timestamp": "2026-12-02T11:59:00+00:00", "username": "test-user-1"},
    {"timestamp": "2026-12-02T12:00:00+00:00", "username": "test-user-2"},
]


def test_alert_id_is_deterministic():
    first = generate_alert_id(
        "CSAI-001", ANCHOR, EVIDENCE, "192.0.2.10"
    )
    second = generate_alert_id(
        "CSAI-001", ANCHOR, EVIDENCE, "192.0.2.10"
    )

    assert first == second


def test_different_entities_have_different_ids():
    first = generate_alert_id(
        "CSAI-001", ANCHOR, EVIDENCE, "192.0.2.10"
    )
    second = generate_alert_id(
        "CSAI-001", ANCHOR, EVIDENCE, "192.0.2.20"
    )

    assert first != second


def test_evidence_order_does_not_change_id():
    first = generate_alert_id(
        "CSAI-001", ANCHOR, EVIDENCE, "192.0.2.10"
    )
    second = generate_alert_id(
        "CSAI-001", ANCHOR, list(reversed(EVIDENCE)), "192.0.2.10"
    )

    assert first == second


def test_modified_evidence_changes_id():
    modified = EVIDENCE + [{"username": "test-user-3"}]

    first = generate_alert_id(
        "CSAI-001", ANCHOR, EVIDENCE, "192.0.2.10"
    )
    second = generate_alert_id(
        "CSAI-001", ANCHOR, modified, "192.0.2.10"
    )

    assert first != second


def test_alert_id_sha256_format():
    identifier = generate_alert_id(
        "CSAI-001", ANCHOR, EVIDENCE, "192.0.2.10"
    )

    prefix, digest = identifier.rsplit("-", 1)

    assert prefix == "CSAI-001"
    assert len(digest) == 64
    assert all(c in "0123456789abcdef" for c in digest)


def test_alert_uses_generated_identifier():
    result = alert(
        "CSAI-001", ANCHOR, EVIDENCE, "medium", "192.0.2.10"
    )

    expected = generate_alert_id(
        "CSAI-001", ANCHOR, EVIDENCE, "192.0.2.10"
    )

    assert result["id"] == expected
