
"""Dashboard educacional offline-first — dados autorizados somente."""

import csv
import json
import tempfile
from pathlib import Path

import pandas as pd
import streamlit as st

from src.engine import read_events, detect, triage, export_report
from src.anomaly import score_alerts
from src.version import VERSION
from src.processing_trace import record_step
from src.upload_security import (
    uploads_enabled,
    validate_upload,
    SAFE_UPLOAD_ERROR,
)

REPOSITORY_URL = (
    "https://github.com/Janice977/cybershield-ai"
)

st.set_page_config(
    page_title=f"CyberShield AI v{VERSION}",
    page_icon="🛡️",
    layout="wide",
)

st.title(f"🛡️ CyberShield AI v{VERSION} | Centro de triagem")

st.caption(
    "Projeto Open Source • regras explicáveis • "
    "IA responsável • segurança defensiva • revisão humana"
)

st.warning(
    "Demonstração educacional: nenhum alerta confirma um ataque. "
    "Não envie dados pessoais, credenciais ou informações "
    "confidenciais a hospedagens públicas."
)

with st.expander("🏛️ Segurança, governança e avaliação científica"):

    st.markdown(
        """
        O CyberShield AI é um projeto experimental, educacional
        e exclusivamente defensivo.

        Integra práticas de:

        - Segurança Cibernética e Blue Team.
        - DevSecOps e qualidade de software.
        - Inteligência Artificial Responsável.
        - Governança, riscos e privacidade.
        - Pesquisa experimental e reprodutibilidade.

        O sistema não executa bloqueios automáticos,
        não realiza intervenções em equipamentos e
        não substitui profissionais de segurança.
        """
    )

    st.markdown(
        f"""
        **Documentação e transparência**

        - [Avaliação científica]({REPOSITORY_URL}/blob/main/docs/EVALUATION.md)
        - [Model Card]({REPOSITORY_URL}/blob/main/docs/MODEL_CARD.md)
        - [Matriz de riscos]({REPOSITORY_URL}/blob/main/docs/RISK_MATRIX.md)
        - [Política de IA Responsável]({REPOSITORY_URL}/blob/main/docs/RESPONSIBLE_AI_POLICY.md)
        - [Plano Diretor Estratégico]({REPOSITORY_URL}/blob/main/MASTER_PLAN.md)
        - [Roadmap tecnológico]({REPOSITORY_URL}/blob/main/docs/ROADMAP.md)
        - [Política de segurança]({REPOSITORY_URL}/blob/main/SECURITY.md)
        """
    )

    st.caption(
        "A documentação de governança não representa certificação, "
        "auditoria independente ou declaração de conformidade integral."
    )


# Configuração dos parâmetros de detecção.

st.sidebar.header("Configuração")

upload_allowed = uploads_enabled()

if upload_allowed:
    mode = st.sidebar.radio(
        "Fonte de dados",
        ["Exemplo sintético", "Enviar CSV/JSON"],
    )
else:
    mode = "Exemplo sintético"

    st.sidebar.info(
        "Demonstração pública: envio de arquivos "
        "desativado por segurança."
    )

fail = st.sidebar.slider(
    "Falhas por janela",
    3,
    15,
    5,
)

spray = st.sidebar.slider(
    "Contas diferentes por origem",
    2,
    12,
    4,
)

win = st.sidebar.slider(
    "Janela (minutos)",
    1,
    60,
    10,
)

processing_trace = []


# Leitura segura dos eventos.

if mode == "Enviar CSV/JSON":

    up = st.file_uploader(
        "Enviar CSV ou JSON autorizado (máximo 5 MB)",
        type=["csv", "json"],
    )

    if not up:
        st.info("Selecione um arquivo para começar.")
        st.stop()

    try:
        suffix = validate_upload(up.name, up.size)

    except ValueError as exc:
        st.error(str(exc))
        st.stop()

    with tempfile.TemporaryDirectory() as temp:

        path = Path(temp) / ("entrada" + suffix)

        path.write_bytes(up.getvalue())

        try:
            events = read_events(
                path,
                trace=processing_trace,
            )

        except (
            ValueError,
            KeyError,
            UnicodeError,
            TypeError,
            OSError,
            csv.Error,
            json.JSONDecodeError,
        ):
            st.error(SAFE_UPLOAD_ERROR)
            st.stop()

else:

    events = read_events(
        Path(__file__).parent / "data" / "sample_events.csv",
        trace=processing_trace,
    )


# Motor de regras defensivas.

alerts = detect(
    events,
    window_minutes=win,
    fail_threshold=fail,
    spray_accounts=spray,
    trace=processing_trace,
)


# Pontuação experimental de inteligência artificial.

scores = score_alerts(
    alerts,
    trace=processing_trace,
)


# Orientações de triagem e revisão humana.

triage_results = [
    triage(a) for a in alerts
]

record_step(
    processing_trace,
    "Triagem",
    f"{len(triage_results)} orientações de revisão humana produzidas.",
)

rule_report = export_report(alerts)

record_step(
    processing_trace,
    "Relatório",
    "Relatório JSON de regras gerado para esta execução.",
)


# Indicadores operacionais da demonstração.

low, med, high = st.columns(3)

low.metric(
    "Eventos válidos",
    len(events),
)

med.metric(
    "Alertas",
    len(alerts),
)

high.metric(
    "Severidade alta",
    sum(a["severity"] == "high" for a in alerts),
)


# Histórico real de processamento.

st.subheader("Histórico real de processamento")

st.caption(
    "Etapas registradas nesta execução do aplicativo, "
    "considerando os dados e parâmetros selecionados. "
    "O processamento ocorre no ambiente que hospeda a aplicação. "
    "O motor de análise não utiliza APIs externas e não representa "
    "monitoramento em tempo real. "
    "O histórico mostra apenas contagens agregadas, "
    "sem IPs, contas ou conteúdo dos eventos."
)

st.dataframe(
    pd.DataFrame(processing_trace),
    hide_index=True,
    use_container_width=True,
)

st.download_button(
    "⬇️ Baixar histórico de processamento (JSON)",
    json.dumps(
        {
            "version": VERSION,
            "type": "internal_processing_trace",
            "origin": (
                "synthetic_demo"
                if mode == "Exemplo sintético"
                else "authorized_local_input"
            ),
            "realtime": False,
            "external_api": False,
            "steps": processing_trace,
        },
        ensure_ascii=False,
        indent=2,
    ),
    file_name=(
        f"cybershield_v{VERSION.replace('.', '')}_historico.json"
    ),
    mime="application/json",
)


# Visualização dos eventos e alertas.

left, right = st.columns([2, 1])

with left:

    st.subheader("Eventos por tipo")

    if events:

        st.bar_chart(
            pd.Series(
                [e["event_type"] for e in events]
            ).value_counts(),
            horizontal=True,
        )

    else:

        st.info("Nenhum evento válido")


with right:

    st.subheader("Alertas por regra")

    if alerts:

        st.bar_chart(
            pd.Series(
                [a["rule_id"] for a in alerts]
            ).value_counts()
        )

    else:

        st.info("Nenhum alerta detectado")


# Investigação orientada.

st.subheader("Investigação orientada")

if not alerts:

    st.success(
        "Nenhuma regra disparou. "
        "Isso não garante ausência de ameaças."
    )

for a, t in zip(alerts, triage_results):

    with st.expander(
        f"{a['severity'].upper()} · "
        f"{a['rule_id']} · "
        f"{a['title']} · "
        f"{a['entity']}"
    ):

        st.write(t["summary"])

        st.write(t["assessment"])

        st.caption(
            f"MITRE ATT&CK (hipótese): "
            f"{a['mitre_attack']} — {t['status']}"
        )

        for step in t["next_steps"]:

            st.write("• " + step)

        st.info(t["privacy_check"])

        st.json(a["evidence"])


# Exportação do relatório de regras.

st.caption(
    "Relatórios completos podem conter identificadores "
    "e evidências provenientes dos dados de entrada. "
    "Em instalações privadas, proteja os arquivos exportados."
)

st.download_button(
    "⬇️ Baixar relatório JSON",
    json.dumps(
        rule_report,
        ensure_ascii=False,
        indent=2,
    ),
    file_name=(
        f"cybershield_v{VERSION.replace('.', '')}_relatorio.json"
    ),
    mime="application/json",
)


# Visualização dos dados processados.

st.subheader("Dados carregados (até 100 linhas)")

if events:

    st.dataframe(
        pd.DataFrame(
            [
                {
                    **e,
                    "timestamp": e["timestamp"].isoformat(),
                }
                for e in events[:100]
            ]
        ),
        use_container_width=True,
    )

st.caption(
    "O motor de análise não utiliza API externa "
    "nem modelo generativo. "
    "A demonstração funcional é distinta da avaliação "
    "científica do motor de regras."
)


# Inteligência artificial experimental.

st.subheader("IA experimental aplicada aos alertas")

st.caption(
    "Modelo Isolation Forest treinado em dados sintéticos "
    "de demonstração. A pontuação não representa "
    "probabilidade de ataque, confirmação de incidente "
    "ou medida calibrada de risco."
)

st.info(
    "A inteligência artificial atua exclusivamente sobre "
    "alertas produzidos pelo motor de regras. "
    "Seu desempenho ainda não foi validado de forma "
    "independente em dados operacionais representativos."
)

if alerts:

    st.dataframe(
        pd.DataFrame(
            [
                {
                    "Regra": x["rule_id"],
                    "Entidade": x["entity"],
                    "Pontuação de anomalia": x["anomaly_score"],
                    "Anomalia (demo)": x["demo_anomaly"],
                }
                for x in scores
            ]
        ),
        use_container_width=True,
    )

    st.download_button(
        "⬇️ Baixar relatório com IA experimental",
        json.dumps(
            {
                "rules": rule_report,
                "ai_experimental": scores,
                "disclaimer": (
                    "IA experimental sobre alertas, "
                    "treinamento sintético e "
                    "validação humana obrigatória"
                ),
            },
            ensure_ascii=False,
            indent=2,
        ),
        file_name=(
            f"cybershield_v{VERSION.replace('.', '')}"
            "_ia_relatorio.json"
        ),
        mime="application/json",
    )

else:

    st.info(
        "Sem alertas das regras para pontuar nesta demonstração."
    )


# Avaliação científica histórica.

st.subheader("🔬 Avaliação científica e reprodutibilidade")

with st.expander("Consultar baseline experimental v1.0.0"):

    st.markdown(
        """
        **Dataset sintético:** v1.0.0

        **Motor de referência:** v3.3.0

        **Unidade de avaliação:** cenário e regra-alvo.

        A baseline histórica contém 16 cenários sintéticos,
        distribuídos entre quatro regras de detecção.
        """
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Cenários sintéticos", 16)

    col2.metric("Regras avaliadas", 4)

    col3.metric("Eventos sintéticos", 36)

    st.table(
        pd.DataFrame(
            [
                {
                    "Métrica": "Verdadeiros positivos",
                    "Baseline": "4",
                },
                {
                    "Métrica": "Verdadeiros negativos",
                    "Baseline": "4",
                },
                {
                    "Métrica": "Falsos positivos",
                    "Baseline": "4",
                },
                {
                    "Métrica": "Falsos negativos",
                    "Baseline": "4",
                },
                {
                    "Métrica": "Accuracy",
                    "Baseline": "50%",
                },
                {
                    "Métrica": "Precision",
                    "Baseline": "50%",
                },
                {
                    "Métrica": "Recall",
                    "Baseline": "50%",
                },
                {
                    "Métrica": "F1-Score",
                    "Baseline": "50%",
                },
                {
                    "Métrica": "False Positive Rate",
                    "Baseline": "50%",
                },
                {
                    "Métrica": "False Negative Rate",
                    "Baseline": "50%",
                },
            ]
        )
    )

    st.warning(
        "Estes valores são resultados históricos de cenários "
        "sintéticos intencionalmente desafiadores. "
        "Não representam a avaliação dos dados atualmente "
        "carregados, nem estimativas de eficácia em ambientes reais."
    )

    st.caption(
        "A avaliação científica contempla o motor de regras "
        "e não mede o desempenho do Isolation Forest. "
        "A baseline foi preservada para comparações futuras."
    )

    st.markdown(
        f"""
        - [Metodologia científica]({REPOSITORY_URL}/blob/main/docs/EVALUATION.md)
        - [Dataset experimental]({REPOSITORY_URL}/blob/main/data/evaluation_scenarios.json)
        - [Baseline histórica]({REPOSITORY_URL}/blob/main/reports/evaluation_baseline_v1.0.0.json)
        - [Workflow de avaliação]({REPOSITORY_URL}/actions/workflows/evaluation.yml)
        """
    )


# Identificação e compromisso institucional do projeto.

st.divider()

st.markdown(
    f"**CyberShield AI Community v{VERSION}**"
)

st.caption(
    "Intelligent Defense. Responsible AI. Trusted Governance."
)

st.caption(
    "Segurança defensiva • Pesquisa experimental • "
    "Transparência • Privacidade • Revisão humana"
)

st.markdown(
    f"[Repositório oficial no GitHub]({REPOSITORY_URL})"
)
