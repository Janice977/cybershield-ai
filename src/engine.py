"""CyberShield AI: defensive, offline-first event analysis."""
from collections import defaultdict
from datetime import datetime, timedelta, timezone
import csv, json, ipaddress
import hashlib
from pathlib import Path
from src.version import VERSION
from src.processing_trace import record_step

RULES = {
 "CSAI-001": ("Possível força bruta", "T1110", "Validar tentativas com a equipe, revisar autenticação e MFA."),
 "CSAI-002": ("Possível pulverização de senhas", "T1110.003", "Confirmar contas-alvo, limites de autenticação e MFA."),
 "CSAI-003": ("Alteração suspeita de parâmetro OT", "T0836", "Acionar responsável OT; conferir manutenção autorizada e telemetria; NÃO alterar remotamente o equipamento."),
 "CSAI-004": ("Evento de malware informado", "T1204", "Isolar somente com autorização, preservar evidências e abrir investigação."),
}

def read_events(path, trace=None):
    path=Path(path)
    if path.stat().st_size>5_000_000: raise ValueError("Arquivo maior que 5 MB")
    if path.suffix.lower()=='.csv':
        with path.open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
    elif path.suffix.lower()=='.json':
        rows=json.loads(path.read_text(encoding='utf-8'))
    else: raise ValueError("Formato suportado: CSV ou JSON")
    if not isinstance(rows,list) or len(rows)>20000: raise ValueError("Esperada lista de até 20.000 eventos")
    record_step(trace, "Leitura", f"{len(rows)} registro(s) lido(s) do formato {path.suffix.lower()[1:].upper()}.")
    events = normalize(rows)
    record_step(trace, "Validação", f"{len(events)} evento(s) válido(s); {len(rows)-len(events)} descartado(s).")
    return events


def normalize(rows):
    out = []
    seen = set()

    for e in rows:
        if not isinstance(e, dict):
            continue

        try:
            dt = datetime.fromisoformat(
                str(e['timestamp']).replace('Z', '+00:00')
            )

            if dt.tzinfo is None:
                continue

            dt = dt.astimezone(timezone.utc)

        except (KeyError, ValueError, TypeError):
            continue

        source = e.get('source')
        event_id = e.get('event_id')

        if (
            isinstance(source, str) and source.strip()
            and isinstance(event_id, str) and event_id.strip()
        ):
            try:
                fingerprint = json.dumps(
                    e,
                    sort_keys=True,
                    ensure_ascii=True,
                    separators=(',', ':'),
                    allow_nan=False
                )

            except (TypeError, ValueError):
                fingerprint = None

            if fingerprint is not None:
                if fingerprint in seen:
                    continue

                seen.add(fingerprint)

        out.append({
            'timestamp': dt,
            'event_type': str(e.get('event_type', ''))[:80],
            'src_ip': str(e.get('src_ip', ''))[:64],
            'username': str(e.get('username', ''))[:100],
            'asset': str(e.get('asset', ''))[:100],
            'value': str(e.get('value', ''))[:100],
            'authorized': str(
                e.get('authorized', '')
            ).strip().lower()
        })

    return sorted(out, key=lambda e: e['timestamp'])


def generate_alert_id(rule_id, anchor, evidence, entity):
    """Generate a stable and deterministic alert ID."""
    identity = {
        "rule_id": rule_id,
        "timestamp": anchor.isoformat(),
        "entity": entity,
        "evidence": sorted(
            json.dumps(
                item,
                sort_keys=True,
                ensure_ascii=False,
                separators=(",", ":")
            )
            for item in evidence
        )
    }

    serialized = json.dumps(
        identity,
        sort_keys=True,
        ensure_ascii=False,
        separators=(",", ":")
    )

    digest = hashlib.sha256(
        serialized.encode("utf-8")
    ).hexdigest()

    return f"{rule_id}-{digest}"

def alert(rule_id, anchor, evidence, severity, entity):
    name, technique, advice = RULES[rule_id]

    return {
        "id": generate_alert_id(rule_id, anchor, evidence, entity),
        "rule_id": rule_id,
        "title": name,
        "severity": severity,
        "entity": entity,
        "timestamp": anchor.isoformat(),
        "evidence_count": len(evidence),
        "evidence": evidence[:10],
        "mitre_attack": technique,
        "recommendation": advice,
        "confidence": "heurística: requer validação humana"
    }



def detect(events, window_minutes=10, fail_threshold=5,
           spray_accounts=4, trace=None):

    events = (
        normalize(events)
        if events and isinstance(events[0].get("timestamp"), str)
        else events
    )

    record_step(
        trace,
        "Detecção",
        f"{len(events)} evento(s) analisado(s); "
        f"janela de {window_minutes} min; "
        f"limiar de {fail_threshold} falha(s) e "
        f"{spray_accounts} conta(s) por origem."
    )

    result = []
    logins = defaultdict(list)
    window = timedelta(minutes=window_minutes)

    for e in events:
        if e["event_type"] == "login_failed" and e["src_ip"]:
            logins[e["src_ip"]].append(e)

    for ip, rows in logins.items():
        rows = sorted(rows, key=lambda e: e["timestamp"])
        left = 0
        fired = set()

        for right, e in enumerate(rows):

            # Start a new occurrence after inactivity.
            if right > 0 and (
                e["timestamp"] - rows[right - 1]["timestamp"]
            ) > window:
                left = right
                fired.clear()

            while e["timestamp"] - rows[left]["timestamp"] > window:
                left += 1

            w = rows[left:right + 1]

            evidence = [
                {
                    "timestamp": x["timestamp"].isoformat(),
                    "username": x["username"]
                }
                for x in w
            ]

            # Brute-force detection.
            if "CSAI-001" not in fired and len(w) >= fail_threshold:
                result.append(
                    alert(
                        "CSAI-001",
                        e["timestamp"],
                        evidence,
                        "high" if len(w) >= 10 else "medium",
                        ip
                    )
                )
                fired.add("CSAI-001")

            # Password spraying detection.
            accounts = {
                x["username"] for x in w if x["username"]
            }

            if (
                "CSAI-002" not in fired
                and len(accounts) >= spray_accounts
            ):
                result.append(
                    alert(
                        "CSAI-002",
                        e["timestamp"],
                        evidence,
                        "high",
                        ip
                    )
                )
                fired.add("CSAI-002")

    for e in events:
        if (
            e["event_type"] == "ot_setpoint_change"
            and e["authorized"] == "false"
        ):
            result.append(
                alert(
                    "CSAI-003",
                    e["timestamp"],
                    [{"asset": e["asset"], "value": e["value"]}],
                    "high",
                    e["asset"] or "OT"
                )
            )

        if e["event_type"] == "malware_detected":
            result.append(
                alert(
                    "CSAI-004",
                    e["timestamp"],
                    [{"asset": e["asset"]}],
                    "high",
                    e["asset"] or "endpoint"
                )
            )

    for rule_id in RULES:
        count = sum(
            a["rule_id"] == rule_id for a in result
        )

        record_step(
            trace,
            f"Regra {rule_id}",
            f"Regra avaliada; {count} alerta(s) gerado(s)."
        )

    record_step(
        trace,
        "Resultado",
        f"{len(result)} alerta(s) no total; "
        f"{sum(a['severity'] == 'high' for a in result)} "
        "de severidade alta."
    )

    return sorted(
        result,
        key=lambda x: (x["severity"] != "high", x["timestamp"])
    )




def triage(a):
    """Explainable deterministic agent; no external AI or automated remediation."""
    return {"summary":f"{a['title']} associado a {a['entity']}.",
     "assessment":f"{a['evidence_count']} evidência(s); severidade {a['severity']}. Indício, não confirmação.",
     "next_steps":["Preservar logs originais e registrar horários (UTC).",
      a['recommendation'],"Correlacionar com outras fontes antes de classificar como incidente confirmado.",
      "Escalar ao responsável e documentar decisões."],
     "privacy_check":"Verificar se dados pessoais foram afetados; não presumir vazamento ou obrigação automática de comunicar à ANPD.",
     "status":"triagem pendente de revisão humana"}

def export_report(alerts):
    return {"project":"CyberShield AI","version":VERSION,"data_origin":"Somente dados fornecidos pelo operador",
      "alerts": [{**a,"triage":triage(a)} for a in alerts],"caution":"Ferramenta de apoio, não valida ataque nem substitui equipe SOC/DPO."}
