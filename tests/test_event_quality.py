"""Unit tests for diagnostic-only telemetry quality assessment."""
from copy import deepcopy
import json

import pytest

from src.event_quality import assess_event_quality


TS = "2026-12-17T12:00:00Z"


def event(**changes):
    return {"timestamp": TS, "event_type": "login_failed",
            "src_ip": "192.0.2.1", "username": "synthetic-user", **changes}


def ot(**changes):
    return {"timestamp": TS, "event_type": "ot_setpoint_change",
            "asset": "synthetic-asset", "value": 0, "authorized": True, **changes}


def counts(rows):
    return {(d["code"], d["field"], d["unit"]): d["count"]
            for d in assess_event_quality(rows)}


def test_empty_and_valid_rows():
    assert assess_event_quality([]) == []
    assert assess_event_quality([event(), event(src_ip="2001:db8::1"), ot(),
                                 {"timestamp": TS, "event_type": "other"}]) == []


def test_invalid_records():
    assert counts([None, 1, [], "text", True]) == {("INVALID_RECORD", None, "record"): 5}


@pytest.mark.parametrize("value", [None, "", "bad", "2026-12-17T12:00:00", 4,
                                    "0001-01-01T00:00:00+01:00"])
def test_invalid_timestamp(value):
    assert counts([event(timestamp=value)]) == {("INVALID_TIMESTAMP", "timestamp", "record"): 1}


def test_missing_timestamp():
    row = event()
    del row["timestamp"]
    assert counts([row]) == {("INVALID_TIMESTAMP", "timestamp", "record"): 1}


@pytest.mark.parametrize("field", ["event_type", "src_ip", "username"])
@pytest.mark.parametrize("value", [None, "", " \t"])
def test_missing_fields(field, value):
    assert counts([event(**{field: value})]) == {("MISSING_FIELD", field, "record"): 1}


@pytest.mark.parametrize("field", ["event_type", "src_ip", "username"])
@pytest.mark.parametrize("value", [False, 42, [], {}])
def test_invalid_field_types(field, value):
    assert counts([event(**{field: value})]) == {("INVALID_FIELD", field, "record"): 1}


@pytest.mark.parametrize("value", ["not-ip", "999.0.0.1", "192.0.2.1/24", " 192.0.2.1"])
def test_invalid_ip(value):
    assert counts([event(src_ip=value)]) == {("INVALID_FIELD", "src_ip", "record"): 1}


@pytest.mark.parametrize("kind", ["ot_setpoint_change", "malware_detected"])
def test_asset_quality(kind):
    rows = [ot(event_type=kind, asset=" "), ot(event_type=kind, asset=1)]
    assert counts(rows) == {("MISSING_FIELD", "asset", "record"): 1,
                            ("INVALID_FIELD", "asset", "record"): 1}


def test_value_missing_but_no_operational_range_assumption():
    assert counts([ot(value=None), ot(value=" "), ot(value=-99999), ot(value="arbitrary")]) == {
        ("MISSING_FIELD", "value", "record"): 2}


@pytest.mark.parametrize("value", [True, False, " true ", "FALSE"])
def test_known_authorization(value):
    assert counts([ot(authorized=value)]) == {}


@pytest.mark.parametrize("value", [None, "", " ", "unknown", 0, 1, [], {}])
def test_unknown_authorization(value):
    assert counts([ot(authorized=value)]) == {("OT_AUTH_UNKNOWN", "authorized", "record"): 1}


def test_absent_authorization():
    row = ot()
    del row["authorized"]
    assert counts([row]) == {("OT_AUTH_UNKNOWN", "authorized", "record"): 1}


def test_canonical_duplicates_and_conflicts():
    a = event(source="sensor-a", event_id="event-a")
    b = dict(reversed(list(a.items())))
    c = {**a, "username": "other"}
    assert counts([a, b, c, c, {**a, "source": "sensor-b"}]) == {
        ("EXACT_DUPLICATE", "event_id", "record"): 2,
        ("CONFLICTING_EVENT_ID", "event_id", "identity_group"): 1}


@pytest.mark.parametrize("source,event_id", [(None, "id"), ("", "id"), ("s", None),
                                              ("s", " "), (1, "id"), ("s", 1)])
def test_identity_must_be_explicit(source, event_id):
    a = event(source=source, event_id=event_id)
    assert counts([a, a]) == {}


def test_identity_not_trimmed_or_collapsed():
    a = event(source="s", event_id="id")
    assert counts([a, {**a, "source": " s"}, {**a, "event_id": "id "}]) == {}


def test_invalid_timestamp_not_used_for_identity():
    a = event(source="s", event_id="id", timestamp="invalid")
    assert counts([a, a, event(source="s", event_id="id")]) == {
        ("INVALID_TIMESTAMP", "timestamp", "record"): 2}


def test_noncanonical_rows_not_used_for_identity():
    a = event(source="s", event_id="id", extra=float("nan"))
    b = event(source="s", event_id="id", extra={1, 2})
    assert counts([a, a, b, b, event(source="s", event_id="id")]) == {}


def test_ot_conflict_counts_groups_and_preserves_type_conflict():
    a = ot(source="s", event_id="id", authorized=True)
    b = {**a, "authorized": " FALSE "}
    c = {**a, "event_type": "malware_detected"}
    assert counts([a, b, b, c, {**a, "source": "other"}]) == {
        ("CONFLICTING_EVENT_ID", "event_id", "identity_group"): 1,
        ("EXACT_DUPLICATE", "event_id", "record"): 1,
        ("OT_AUTH_CONFLICT", "authorized", "identity_group"): 1}


def test_unknown_or_invalid_timestamp_not_ot_conflict():
    a = ot(source="s", event_id="id", authorized=True)
    b = {**a, "authorized": None}
    c = {**a, "authorized": False, "timestamp": "bad"}
    assert counts([a, b, c]) == {
        ("CONFLICTING_EVENT_ID", "event_id", "identity_group"): 1,
        ("INVALID_TIMESTAMP", "timestamp", "record"): 1,
        ("OT_AUTH_UNKNOWN", "authorized", "record"): 1}


def test_out_of_order_compares_high_water_mark_in_utc():
    rows = [event(), event(timestamp="2026-12-17T09:00:00-03:00"),
            event(timestamp="2026-12-17T11:00:00Z"), event(timestamp="bad"),
            event(timestamp="2026-12-17T11:30:00Z"),
            event(timestamp="2026-12-17T12:01:00Z")]
    assert counts(rows) == {("INVALID_TIMESTAMP", "timestamp", "record"): 1,
                            ("OUT_OF_ORDER", "timestamp", "record"): 2}


def test_output_schema_privacy_determinism_and_no_mutation():
    a = event(source="private-collector", event_id="private-id",
              src_ip="private-address", username="private-account")
    rows = [None, a, deepcopy(a), ot(asset="private-asset", authorized="private-auth")]
    before = deepcopy(rows)
    result = assess_event_quality(rows)
    assert rows == before
    assert result == assess_event_quality(rows)
    assert len(result) == len({(d["code"], d["field"], d["unit"]) for d in result})
    assert [(d["code"], d["field"] or "") for d in result] == sorted(
        (d["code"], d["field"] or "") for d in result)
    for d in result:
        assert set(d) == {"code", "field", "count", "unit", "message", "requires_human_review"}
        assert type(d["count"]) is int and d["count"] > 0
        assert d["requires_human_review"] is True
        assert d["unit"] in {"record", "identity_group"}
        assert isinstance(d["message"], str) and d["message"]
    assert "private-" not in json.dumps(result)
    result[0]["message"] = "changed"
    assert result != assess_event_quality(rows)
