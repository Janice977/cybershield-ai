"""Aggregated telemetry quality diagnostics; not security alerts."""

from collections import Counter, defaultdict
from datetime import datetime, timezone
import ipaddress
import json


_MESSAGES = {
    "INVALID_RECORD": "Revisar o formato do registro.",
    "INVALID_TIMESTAMP": "Revisar relógio, fuso horário e ingestão.",
    "MISSING_FIELD": "Obter evidência complementar para o campo.",
    "INVALID_FIELD": "Revisar o formato e a coleta do campo.",
    "EXACT_DUPLICATE": "Revisar a duplicação na ingestão.",
    "CONFLICTING_EVENT_ID": "Preservar e confrontar as evidências conflitantes.",
    "OUT_OF_ORDER": "Revisar a ordem de chegada dos registros.",
    "OT_AUTH_UNKNOWN": "Solicitar validação humana da autorização OT.",
    "OT_AUTH_CONFLICT": "Confrontar os relatos de autorização OT com o responsável.",
}


def _missing(value):
    return value is None or (isinstance(value, str) and not value.strip())


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def _timestamp(row):
    try:
        dt = datetime.fromisoformat(str(row["timestamp"]).replace("Z", "+00:00"))
        if dt.tzinfo is None:
            return None
        return dt.astimezone(timezone.utc)
    except (KeyError, TypeError, ValueError, OverflowError):
        return None


def _authorization(value):
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        text = value.strip().lower()
        if text == "true":
            return True
        if text == "false":
            return False
    return None


def _canonical(row):
    try:
        return json.dumps(row, sort_keys=True, ensure_ascii=True,
                          separators=(",", ":"), allow_nan=False)
    except (TypeError, ValueError, OverflowError, RecursionError):
        return None


def assess_event_quality(rows) -> list[dict]:
    """Assess raw records without mutation, I/O or incident classification.

    Counts refer to raw records or explicit identity groups. Conditions can
    overlap. Identity diagnostics require a valid timestamp and a serializable
    record, following the engine's conservative deduplication semantics.
    """
    counts = Counter()
    identities = defaultdict(set)
    authorizations = defaultdict(set)
    latest = None

    def add(code, field=None, unit="record"):
        counts[(code, field, unit)] += 1

    def check_text(row, field):
        value = row.get(field)
        if _missing(value):
            add("MISSING_FIELD", field)
        elif not _text(value):
            add("INVALID_FIELD", field)
        elif field == "src_ip":
            try:
                ipaddress.ip_address(value)
            except ValueError:
                add("INVALID_FIELD", field)

    for row in rows:
        if not isinstance(row, dict):
            add("INVALID_RECORD")
            continue

        dt = _timestamp(row)
        if dt is None:
            add("INVALID_TIMESTAMP", "timestamp")
        elif latest is not None and dt < latest:
            add("OUT_OF_ORDER", "timestamp")
        else:
            latest = dt

        check_text(row, "event_type")
        kind = row.get("event_type")
        auth = None
        if kind == "login_failed":
            check_text(row, "src_ip")
            check_text(row, "username")
        elif kind == "ot_setpoint_change":
            check_text(row, "asset")
            # Preserve the engine's permissive value representation; no
            # operational range or numeric type is assumed for an OT asset.
            if _missing(row.get("value")):
                add("MISSING_FIELD", "value")
            auth = _authorization(row.get("authorized"))
            if auth is None:
                add("OT_AUTH_UNKNOWN", "authorized")
        elif kind == "malware_detected":
            check_text(row, "asset")

        source, event_id = row.get("source"), row.get("event_id")
        if dt is None or not (_text(source) and _text(event_id)):
            continue
        fingerprint = _canonical(row)
        if fingerprint is None:
            continue
        identity = (source, event_id)
        if fingerprint in identities[identity]:
            add("EXACT_DUPLICATE", "event_id")
        else:
            identities[identity].add(fingerprint)
        if kind == "ot_setpoint_change" and auth is not None:
            authorizations[identity].add(auth)

    for fingerprints in identities.values():
        if len(fingerprints) > 1:
            add("CONFLICTING_EVENT_ID", "event_id", "identity_group")
    for values in authorizations.values():
        if len(values) > 1:
            add("OT_AUTH_CONFLICT", "authorized", "identity_group")

    return [
        {"code": code, "field": field, "count": counts[(code, field, unit)],
         "unit": unit, "message": _MESSAGES[code], "requires_human_review": True}
        for code, field, unit in sorted(
            counts, key=lambda key: (key[0], key[1] is not None, key[1] or "", key[2])
        )
    ]
