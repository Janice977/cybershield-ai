"""Dashboard educacional offline-first — dados autorizados somente."""

import csv
import json
import tempfile
from pathlib import Path

import pandas as pd
import streamlit as st

from src.engine import read_events, detect, triage, export_report
from src.anomaly import score_alerts
from src.explainability import explain_alert
from src.version import VERSION
from src.processing_trace import record_step
from src.upload_security import uploads_enabled, validate_upload, SAFE_UPLOAD_ERROR

REPOSITORY_URL = "https://github.com/Janice977/cybershield-ai"

st.set_page_config(
    page_title=f"CyberShield AI v{VERSION}", page_icon="🛡️", layout="wide"
)
st.title(f"🛡️ CyberShield AI v{VERSION} | Centro de triagem")
st.caption(
    "Projeto Open Source • regras explicáveis • IA responsável • "
    "segurança defensiva • revisão humana"
)
st.warning(
    "Demonstração educacional: nenhum alerta confirma um ataque. "
    "Não envie dados pessoais, credenciais ou informações confidenciais "
    "a hospedagens públicas."
)

with st.expander("🏛️ Segurança, governança e avaliação científica"):
    st.markdown(
        "O CyberShield AI é um projeto experimental, educacional e "
        "exclusivamente defensivo. Integra práticas de segurança cibernética, "
        "Blue Team, DevSecOps, IA responsável, governança, riscos, privacidade "
        "e pesquisa experimental. O sistema não executa bloqueios automáticos "
        "nem intervenções em equipamentos e não substitui profissionais de segurança."
    )
    st.markdown(
        f"**Documentação e transparência**\n\n"
        f"- [Avaliação científica]({REPOSITORY_URL}/blob/main/docs/EVALUATION.md)\n"
        f"- [Model Card]({REPOSITORY_URL}/blob/main/docs/MODEL_CARD.md)\n"
        f"- [Protocolo de XAI]({REPOSITORY_URL}/blob/main/docs/XAI_PROTOCOL.md)\n"
        f"- [Resultados experimentais de XAI]({REPOSITORY_URL}/blob/main/docs/XAI_EVALUATION_RESULTS.md)\n"
        f"- [Matriz de riscos]({REPOSITORY_URL}/blob/main/docs/RISK_MATRIX.md)\n"
        f"- [Política de IA Responsável]({REPOSITORY_URL}/blob/main/docs/RESPONSIBLE_AI_POLICY.md)\n"
        f"- [Plano Diretor Estratégico]({REPOSITORY_URL}/blob/main/MASTER_PLAN.md)\n"
        f"- [Roadmap tecnológico]({REPOSITORY_URL}/blob/main/docs/ROADMAP.md)\n"
        f"- [Política de segurança]({REPOSITORY_URL}/blob/main/SECURITY.md)"
    )
    st.caption(
        "A documentação não representa certificação, auditoria independente "
        "ou declaração de conformidade integral."
    )

# Configuração dos parâmetros de detecção.
st.sidebar.header("Configuração")
upload_allowed = uploads_enabled()
if upload_allowed:
    mode = st.sidebar.radio("Fonte de dados", ["Exemplo sintético", "Enviar CSV/JSON"])
else:
    mode = "Exemplo sintético"
    st.sidebar.info("Demonstração pública: envio de arquivos desativado por segurança.")

fail = st.sidebar.slider("Falhas por janela", 3, 15, 5)
spray = st.sidebar.slider("Contas diferentes por origem", 2, 12, 4)
win = st.sidebar.slider("Janela (minutos)", 1, 60, 10)
processing_trace = []

# Leitura dos eventos e validação de uploads.
if mode == "Enviar CSV/JSON":
    up = st.file_uploader(
        "Enviar CSV ou JSON autorizado (máximo 5 MB)", type=["csv", "json"]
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
            events = read_events(path, trace=processing_trace)
        except (ValueError, KeyError, UnicodeError, TypeError, OSError, csv.Error, json.JSONDecodeError):
            st.error(SAFE_UPLOAD_ERROR)
            st.stop()
else:
    events = read_events(
        Path(__file__).parent / "data" / "sample_events.csv", trace=processing_trace
    )

# Motor de regras, pontuação experimental e triagem.
alerts = detect(
    events, window_minutes=win, fail_threshold=fail,
    spray_accounts=spray, trace=processing_trace,
)
scores = score_alerts(alerts, trace=processing_trace)
triage_results = [triage(a) for a in alerts]
record_step(
    processing_trace, "Triagem",
    f"{len(triage_results)} orientações de revisão humana produzidas.",
)
rule_report = export_report(alerts)
record_step(
    processing_trace, "Relatório", "Relatório JSON de regras gerado para esta execução."
)

low, med, high = st.columns(3)
low.metric("Eventos válidos", len(events))
med.metric("Alertas", len(alerts))
high.metric("Severidade alta", sum(a["severity"] == "high" for a in alerts))

# Histórico real de processamento.
st.subheader("Histórico real de processamento")
st.caption(
    "Etapas registradas nesta execução do aplicativo, considerando os dados e "
    "parâmetros selecionados. O processamento ocorre no ambiente que hospeda "
    "a aplicação. O motor de análise não utiliza APIs externas e não representa "
    "monitoramento em tempo real. O histórico mostra contagens agregadas, "
    "sem IPs, contas ou conteúdo dos eventos."
)
st.dataframe(pd.DataFrame(processing_trace), hide_index=True, use_container_width=True)
st.download_button(
    "⬇️ Baixar histórico de processamento (JSON)",
    json.dumps(
        {
            "version": VERSION,
            "type": "internal_processing_trace",
            "origin": "synthetic_demo" if mode == "Exemplo sintético" else "authorized_local_input",
            "realtime": False,
            "external_api": False,
            "steps": processing_trace,
        },
        ensure_ascii=False, indent=2,
    ),
    file_name=f"cybershield_v{VERSION.replace('.', '')}_historico.json",
    mime="application/json",
)

# Visualização de eventos e alertas.
left, right = st.columns([2, 1])
with left:
    st.subheader("Eventos por tipo")
    if events:
        st.bar_chart(pd.Series([e["event_type"] for e in events]).value_counts(), horizontal=True)
    else:
        st.info("Nenhum evento válido")
with right:
    st.subheader("Alertas por regra")
    if alerts:
        st.bar_chart(pd.Series([a["rule_id"] for a in alerts]).value_counts())
    else:
        st.info("Nenhum alerta detectado")

st.subheader("Investigação orientada")
if not alerts:
    st.success("Nenhuma regra disparou. Isso não garante ausência de ameaças.")
for a, t in zip(alerts, triage_results):
    with st.expander(f"{a['severity'].upper()} · {a['rule_id']} · {a['title']} · {a['entity']}"):
        st.write(t["summary"])
        st.write(t["assessment"])
        st.caption(f"MITRE ATT&CK (hipótese): {a['mitre_attack']} — {t['status']}")
        for step in t["next_steps"]:
            st.write("• " + step)
        st.info(t["privacy_check"])
        st.json(a["evidence"])

st.caption(
    "Relatórios completos podem conter identificadores e evidências provenientes "
    "dos dados de entrada. Em instalações privadas, proteja os arquivos exportados."
)
st.download_button(
    "⬇️ Baixar relatório JSON",
    json.dumps(rule_report, ensure_ascii=False, indent=2),
    file_name=f"cybershield_v{VERSION.replace('.', '')}_relatorio.json",
    mime="application/json",
)

st.subheader("Dados carregados (até 100 linhas)")
if events:
    st.dataframe(
        pd.DataFrame([{**e, "timestamp": e["timestamp"].isoformat()} for e in events[:100]]),
        use_container_width=True,
    )
st.caption(
    "O motor de análise não utiliza API externa nem modelo generativo. "
    "A demonstração funcional é distinta da avaliação científica do motor de regras."
)

# Pontuação experimental: separada das regras e sem ações automatizadas.
st.subheader("IA experimental aplicada aos alertas")
st.caption(
    "Modelo Isolation Forest treinado em dados sintéticos de demonstração. "
    "A pontuação não representa probabilidade de ataque, confirmação de incidente "
    "ou medida calibrada de risco."
)
st.info(
    "A IA atua exclusivamente sobre alertas produzidos pelo motor de regras. "
    "Seu desempenho ainda não foi validado de forma independente em dados "
    "operacionais representativos."
)
if alerts:
    st.dataframe(
        pd.DataFrame([
            {
                "Regra": x["rule_id"],
                "Entidade": x["entity"],
                "Pontuação de anomalia": x["anomaly_score"],
                "Anomalia (demo)": x["demo_anomaly"],
            }
            for x in scores
        ]),
        use_container_width=True,
    )
    st.download_button(
        "⬇️ Baixar relatório com IA experimental",
        json.dumps(
            {
                "rules": rule_report,
                "ai_experimental": scores,
                "disclaimer": "IA experimental sobre alertas, treinamento sintético e validação humana obrigatória",
            },
            ensure_ascii=False, indent=2,
        ),
        file_name=f"cybershield_v{VERSION.replace('.', '')}_ia_relatorio.json",
        mime="application/json",
    )
else:
    st.info("Sem alertas das regras para pontuar nesta demonstração.")

# Explainable AI: análise local sob demanda, sem alterar alertas ou relatórios.
st.subheader("🧠 Explainable AI — sensibilidade local experimental")
st.caption(
    "Análise de um alerta por vez, com o mesmo Isolation Forest e uma referência "
    "sintética fixa. Os contrastes são hipóteses matemáticas, não evidências reais, "
    "causas de ataques ou recomendações de mudança de prioridade."
)
if not alerts:
    st.info("Nenhum alerta disponível para explicação.")
elif st.checkbox("Exibir explicação experimental de um alerta", key="xai_enabled"):
    selected_index = st.selectbox(
        "Selecionar alerta para análise XAI",
        options=list(range(len(alerts))),
        format_func=lambda i: f"Alerta {i + 1} · {alerts[i]['rule_id']}",
        key="xai_selected_alert",
    )
    # A seleção usa posição e regra, sem expor entidade, IP ou ID do alerta.
    try:
        explanation = explain_alert(alerts[selected_index])
    except (ValueError, TypeError, RuntimeError, OverflowError):
        st.error(
            "Explicação indisponível por falha no cálculo experimental. "
            "As evidências e a triagem originais permanecem disponíveis."
        )
    else:
        if explanation["status"] != "available":
            reasons = {
                "invalid_alert": "Alerta inválido.",
                "missing_or_invalid_alert_id": "Identificador do alerta ausente ou inválido.",
                "unknown_rule": "Regra não contemplada pelo método.",
                "missing_or_invalid_severity": "Severidade ausente ou inválida.",
                "missing_or_invalid_evidence_count": "Contagem de evidências ausente ou inválida.",
                "invalid_feature_vector": "Vetor de características inválido.",
            }
            st.warning(
                "Explicação indisponível: "
                + reasons.get(explanation["reason"], "Entrada não suportada.")
                + " Nenhuma conclusão adicional pode ser inferida."
            )
        else:
            def xai_support(value):
                return "Coincide" if value else "Sem coincidência"

            def xai_prediction(value):
                return "Anomalia (demo)" if value else "Não sinalizado (demo)"

            score_col, ref_col, support_col = st.columns(3)
            score_col.metric("Pontuação original", f"{explanation['decision_score']:.12g}")
            ref_col.metric("Pontuação da referência", f"{explanation['reference_score']:.12g}")
            support_col.metric(
                "Suporte sintético observado",
                xai_support(explanation["observed_in_training_support"]),
            )
            st.caption(
                f"Classificação original: {xai_prediction(explanation['demo_anomaly'])} · "
                f"Referência: {xai_prediction(explanation['reference_demo_anomaly'])} · "
                f"Suporte da referência: {xai_support(explanation['reference_in_training_support'])}. "
                "A pontuação negativa indica anomalia na demonstração; "
                "a classificação utiliza a saída do modelo, sem arredondamento."
            )
            if not explanation["observed_in_training_support"]:
                st.warning("O vetor observado não coincide exatamente com a amostra sintética.")
            if not explanation["reference_in_training_support"]:
                st.warning("O vetor de referência não coincide exatamente com a amostra sintética.")
            if explanation["evidence_count_clipped"]:
                st.warning("O extrator do modelo limitou a contagem de evidências a 100.")

            st.markdown("**Características do modelo e referência fixa**")
            st.dataframe(pd.DataFrame([
                {"Característica": name, "Observado": value,
                 "Referência": explanation["reference_features"][name]}
                for name, value in explanation["features"].items()
            ]), hide_index=True, use_container_width=True)

            block_labels = {
                "evidence_count": "Contagem de evidências",
                "severity_high": "Severidade alta",
                "rule_category": "Categoria da regra",
            }
            rows = [
                {
                    "Bloco": block_labels[c["block"]],
                    "Pontuação hipotética": c["decision_score"],
                    "Delta": c["delta"],
                    "Classificação hipotética": xai_prediction(c["demo_anomaly"]),
                    "Mudou classificação?": "Sim" if c["prediction_changed"] else "Não",
                    "Suporte sintético": xai_support(c["in_training_support"]),
                }
                for c in explanation["contrasts"]
            ]
            contrasts = pd.DataFrame(rows)
            st.markdown("**Contrastes hipotéticos independentes**")
            st.caption(
                "Cada bloco é substituído pelos valores da referência, mantendo os demais "
                "inalterados. Delta = pontuação hipotética menos pontuação original. "
                "Delta positivo indica menor atipicidade; negativo, maior atipicidade. "
                "Diferenças absolutas de até 1e-12 são tratadas como não detectáveis. "
                "Os deltas não são aditivos nem medem importância causal."
            )
            st.dataframe(contrasts, hide_index=True, use_container_width=True)
            st.bar_chart(contrasts.set_index("Bloco")["Delta"])
            if any(not c["in_training_support"] for c in explanation["contrasts"]):
                st.warning(
                    "Há contrastes sem coincidência na amostra sintética. "
                    "São matematicamente válidos, mas requerem cautela adicional."
                )
            with st.expander("Consultar vetores hipotéticos e limitações de XAI"):
                st.dataframe(pd.DataFrame([
                    {"Bloco": block_labels[c["block"]], **c["hypothetical_features"]}
                    for c in explanation["contrasts"]
                ]), hide_index=True, use_container_width=True)
                for limitation in explanation["limitations"]:
                    st.write("• " + limitation)
                st.caption(
                    "Método: " + explanation["method"] + " · Esquema: "
                    + explanation["schema_version"]
                )
            st.info(
                "Revisão humana necessária: considere as evidências originais e o contexto "
                "operacional. Suporte sintético não demonstra plausibilidade operacional. "
                "Nenhuma ação automática é executada."
            )
    st.caption(
        "A explicação sob demanda é separada do histórico de processamento e dos "
        "relatórios existentes; não há nova exportação de XAI nesta etapa."
    )
else:
    st.caption("Ative a opção acima para calcular a explicação local de um alerta.")

# Baseline histórica: valores fixos, separados da execução atual.
st.subheader("🔬 Avaliação científica e reprodutibilidade")
with st.expander("Consultar baseline experimental v1.0.0"):
    st.markdown(
        "**Dataset sintético:** v1.0.0\n\n"
        "**Motor de referência:** v3.3.0\n\n"
        "**Unidade de avaliação:** cenário e regra-alvo.\n\n"
        "A baseline histórica contém 16 cenários sintéticos, distribuídos "
        "entre quatro regras de detecção."
    )
    col1, col2, col3 = st.columns(3)
    col1.metric("Cenários sintéticos", 16)
    col2.metric("Regras avaliadas", 4)
    col3.metric("Eventos sintéticos", 36)
    st.table(pd.DataFrame([
        {"Métrica": "Verdadeiros positivos", "Baseline": "4"},
        {"Métrica": "Verdadeiros negativos", "Baseline": "4"},
        {"Métrica": "Falsos positivos", "Baseline": "4"},
        {"Métrica": "Falsos negativos", "Baseline": "4"},
        {"Métrica": "Accuracy", "Baseline": "50%"},
        {"Métrica": "Precision", "Baseline": "50%"},
        {"Métrica": "Recall", "Baseline": "50%"},
        {"Métrica": "F1-Score", "Baseline": "50%"},
        {"Métrica": "False Positive Rate", "Baseline": "50%"},
        {"Métrica": "False Negative Rate", "Baseline": "50%"},
    ]))
    st.warning(
        "Estes valores são resultados históricos de cenários sintéticos "
        "intencionalmente desafiadores, construídos com conhecimento das regras. "
        "Não representam a avaliação dos dados atualmente carregados nem "
        "estimativas de eficácia em ambientes reais."
    )
    st.caption(
        "A avaliação contempla o motor de regras, não o desempenho do Isolation Forest. "
        "A baseline foi preservada para comparações futuras."
    )
    st.markdown(
        f"- [Metodologia científica]({REPOSITORY_URL}/blob/main/docs/EVALUATION.md)\n"
        f"- [Dataset experimental]({REPOSITORY_URL}/blob/main/data/evaluation_scenarios.json)\n"
        f"- [Baseline histórica]({REPOSITORY_URL}/blob/main/reports/evaluation_baseline_v1.0.0.json)\n"
        f"- [Workflow de avaliação]({REPOSITORY_URL}/actions/workflows/evaluation.yml)"
    )

st.divider()
st.markdown(f"**CyberShield AI Community v{VERSION}**")
st.caption("Intelligent Defense. Responsible AI. Trusted Governance.")
st.caption("Segurança defensiva • Pesquisa experimental • Transparência • Privacidade • Revisão humana")
st.markdown(f"[Repositório oficial no GitHub]({REPOSITORY_URL})")
