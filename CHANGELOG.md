# 🛡️ CyberShield AI — Changelog

**Version History & Technical Evolution**

Este documento registra as principais alterações, melhorias, correções,
controles de segurança e entregas de governança do CyberShield AI Community.

O projeto adota os princípios de versionamento semântico (Semantic Versioning)
e mantém um histórico transparente de sua evolução tecnológica.

Referências: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) e
[Semantic Versioning](https://semver.org/).

## [Unreleased]

Nenhuma alteração funcional posterior à versão 3.4.0 registrada neste documento.
As revisões documentais pós-lançamento são registradas junto à versão 3.4.0.

## [3.4.0] - 2026-12-11

**Security, Governance & Quality Foundation**

**Status:** publicada oficialmente em 11/12/2026, com demonstração sintética
validada no Streamlit. Projeto experimental, educacional e defensivo.

- [Release oficial v3.4.0](https://github.com/Janice977/cybershield-ai/releases/tag/v3.4.0).
- [Tag v3.4.0](https://github.com/Janice977/cybershield-ai/tree/v3.4.0).
- [Commit de lançamento `b02dc4b`](https://github.com/Janice977/cybershield-ai/commit/b02dc4b1d176ad7d0995f4b14982a2fe98b56705).
- [Demonstração pública](https://cybershield-ai-community.streamlit.app/).

A publicação identifica uma versão do projeto e não constitui certificação
ou comprovação de prontidão para ambientes de produção.

Esta versão consolida os fundamentos de segurança, qualidade de software,
pesquisa experimental, rastreabilidade e governança de inteligência artificial.

### Added — Adicionado

#### Engenharia e qualidade de software

- Identificadores determinísticos de alertas com SHA-256.
- Testes automatizados de estabilidade dos identificadores.
- Testes de correlação de eventos de autenticação.
- Deduplicação conservadora de registros.
- Testes de deduplicação de eventos.
- Contabilização de eventos válidos, inválidos e duplicados.
- Ampliação dos testes de rastreabilidade.

#### Avaliação científica

- Módulo de cálculo de métricas de detecção: matriz de confusão, Accuracy,
  Precision, Recall, F1-Score e taxas de falsos positivos e negativos.
- Dataset sintético rotulado e versionado.
- Avaliação experimental por cenário e respectiva regra-alvo.
- Resultados agregados e individuais por regra.
- Geração automatizada de relatórios JSON.
- Registro SHA-256 do dataset.
- Verificação automatizada da reprodutibilidade no mesmo ambiente.
- Preservação da baseline científica do dataset v1.0.0.
- Workflow de avaliação científica no GitHub Actions.

#### Segurança e DevSecOps

- Análise estática de segurança com Bandit SAST.
- Critérios automatizados de segurança.
- Geração de relatórios de análise estática e disponibilização como artefatos
  do workflow, sujeitos ao período de retenção configurado.

#### Governança e IA responsável

- Model Card do Isolation Forest.
- Matriz preliminar de gestão de riscos.
- Documentação de controles de segurança e governança.
- Política de Inteligência Artificial Responsável.
- Documentação da metodologia de avaliação científica.
- Critérios de transparência e integridade científica.
- Seções de governança e baseline experimental na interface Streamlit.

### Changed — Alterado

- Aprimoramento da correlação temporal de eventos.
- Aprimoramento da rastreabilidade do processamento.
- Diferenciação entre registros inválidos e duplicados.
- Atualização das versões das GitHub Actions.
- Revisão das permissões e automações de qualidade e segurança.
- Atualização da documentação principal README.md.
- Atualização do planejamento tecnológico ROADMAP.md.
- Ampliação da documentação sobre limitações da IA.
- Fortalecimento dos princípios de supervisão humana.
- Atualização dos avisos de privacidade e dos links de governança na interface.
- Substituição das referências à avaliação v2.2 na interface por informações
  sobre a baseline histórica do dataset v1.0.0.
- Atualização do versionamento centralizado em `src/version.py` para 3.4.0.
- Atualização da asserção de versão em `tests/test_processing_trace.py`.

### Fixed — Corrigido

- Instabilidade dos identificadores de alertas.
- Inconsistências identificadas durante os testes de correlação de eventos.
- Tratamento de registros duplicados idênticos, preservando registros
  conflitantes e registros sem identificadores adequados à deduplicação.
- Contabilização de registros descartados no histórico de processamento.
- Incompatibilidade da asserção de versão após o versionamento para 3.4.0,
  sem remover a verificação explícita da versão.

### Security — Segurança

- Gate do Bandit com falha em caso de ocorrências de severidade média ou alta
  ou erros de análise.
- Manutenção da auditoria automatizada de dependências com pip-audit.
- Permissões restritas nas automações.
- Preservação das restrições de upload na demonstração pública.
- Orientações de proteção de dados e privacidade, incluindo cuidados com
  identificadores e evidências nos relatórios completos exportados.
- Documentação dos riscos associados ao modelo de IA.

### Evidências técnicas pré-lançamento

Resultados históricos registrados em 10/12/2026, no commit `c92c106`:

| Indicador | Resultado |
|---|---:|
| Testes aprovados em Python 3.11 | 70 |
| Testes aprovados em Python 3.12 | 70 |
| Execuções de testes aprovadas | 140 |
| Ocorrências Bandit LOW | 0 |
| Ocorrências Bandit MEDIUM | 0 |
| Ocorrências Bandit HIGH | 0 |
| Erros de análise Bandit | 0 |
| Cenários científicos | 16 |
| Eventos sintéticos no dataset | 36 |
| Regras avaliadas | 4 |
| Riscos documentados | 20 |
| Controles registrados | 20 |

Referências históricas: workflow de testes (execução 59), Bandit (execução 14)
e avaliação científica (execução 20). As 140 execuções correspondem a 70 testes executados em duas
versões do Python, não a 140 testes distintos.

Na revisão de 11/12/2026 do [PR #24](https://github.com/Janice977/cybershield-ai/pull/24),
os quatro checks foram aprovados após o commit `3bc9037`:

| Controle | Resultado |
|---|---|
| Testes Python 3.11 | Aprovado |
| Testes Python 3.12 | Aprovado |
| Bandit SAST | Aprovado |
| Avaliação científica | Aprovado |

A [auditoria manual de dependências #9](https://github.com/Janice977/cybershield-ai/actions/runs/48845927951)
foi aprovada na branch `release/v3.4.0`, no commit `3bc9037`, em 11/12/2026.
O comando `python -m pip_audit -r requirements.txt` retornou
`No known vulnerabilities found`. O resultado se limita às dependências
examinadas, ao ambiente e ao momento da execução.

O PR #24 apresentou novamente quatro checks aprovados após os commits
`ed8a50c` e `83f6ab1` (último commit antes da integração), sem conflitos
com a branch main. A auditoria de dependências registrada foi pré-merge;
não representa uma nova execução no commit de lançamento.

A aprovação dos testes não demonstra cobertura integral do código. Os
resultados do Bandit referem-se ao escopo analisado e não garantem ausência
absoluta de vulnerabilidades.

### Evidências técnicas pós-merge

Após a integração do [PR #24](https://github.com/Janice977/cybershield-ai/pull/24),
os três workflows abaixo foram aprovados no commit de lançamento `b02dc4b`,
em 11/12/2026:

| Workflow | Execução | Resultado |
|---|---:|---|
| Testes Python 3.11 e 3.12 | 73 | Aprovado |
| Bandit SAST | 28 | Aprovado |
| Avaliação científica | 34 | Aprovado |

[Histórico de execuções da branch main](https://github.com/Janice977/cybershield-ai/actions?query=branch%3Amain).
Os resultados acima registram a aprovação dos workflows, não uma nova
contagem detalhada de testes ou ocorrências de segurança.

### Baseline científica preservada

- Dataset experimental: v1.0.0.
- Motor de referência histórico: v3.3.0.
- Motor da avaliação de pré-lançamento: v3.4.0 (execução 28 do workflow de avaliação).
- Unidade de avaliação: cenário e respectiva regra-alvo.
- Parâmetros: janela de 10 minutos, limiar de 5 falhas e 4 contas por origem.

| Métrica | v3.3.0 | v3.4.0 |
|---|---:|---:|
| Verdadeiros positivos | 4 | 4 |
| Verdadeiros negativos | 4 | 4 |
| Falsos positivos | 4 | 4 |
| Falsos negativos | 4 | 4 |
| Accuracy | 50% | 50% |
| Precision | 50% | 50% |
| Recall | 50% | 50% |
| F1-Score | 50% | 50% |
| Taxa de falsos positivos | 50% | 50% |
| Taxa de falsos negativos | 50% | 50% |

SHA-256 do dataset, conferido sobre o arquivo recebido:

```text
21a649fece5acdd931d4170c758d957140d4fb8d8e0d6a07a83d0fe787597c37
```

SHA-256 do relatório histórico v3.3.0:

```text
5fb238a82aefcaa6825060181b1a45cfd8bf349a04f8844ae7d483bfe9e3b49e
```

SHA-256 do relatório v3.4.0 recebido da execução 28 da avaliação:

```text
967f7a2c649d3dae37cb946004ec5d32c6c84b8e68492a37c18b172d979299fc
```

Na comparação dos arquivos recebidos, os relatórios JSON foram idênticos
byte a byte após normalizar somente o campo `engine_version` em memória.
Todos os resultados por cenário e por regra foram preservados. Nenhum arquivo
original foi alterado nessa comparação.

O dataset foi intencionalmente construído com conhecimento das regras,
incluindo cenários sintéticos desafiadores, telemetria incompleta, atividades
legítimas semelhantes a ataques e informações incorretas. Não constitui
uma amostra independente ou representativa de ambientes operacionais.

Os resultados constituem uma referência experimental, não uma estimativa
de eficácia em ambientes reais. A avaliação contempla a regra-alvo de cada
cenário, não o desempenho do Isolation Forest nem todos os efeitos entre regras.
A comparação de relatórios não equivale a uma nova execução independente do motor.

A baseline histórica permanece preservada para futuras comparações.

### Validação funcional pós-lançamento

Resultados observados na demonstração pública v3.4.0 em 11/12/2026:

| Indicador | Resultado |
|---|---:|
| Eventos válidos | 12 |
| Eventos inválidos | 0 |
| Eventos duplicados | 0 |
| Alertas gerados | 4 |
| Alertas de severidade alta | 3 |
| Alertas de severidade média | 1 |
| Alertas pontuados pela IA (contagem no histórico) | 4 |
| Anomalias experimentais (contagem no histórico) | 2 |
| Orientações de triagem | 4 |
| Etapas de processamento | 11 |

Foram conferidos os arquivos exportados `cybershield_v340_historico.json`
e `cybershield_v340_relatorio.json`. Ambos registram a versão 3.4.0;
as contagens de alertas, severidades e orientações de triagem são consistentes.
Os quatro alertas possuem identificadores distintos e as contagens de
evidências correspondem às listas de evidências exportadas.

O histórico identifica a origem sintética e registra contagens agregadas
relativas à IA. O relatório de regras não inclui pontuações individuais do
Isolation Forest e não identifica explicitamente a origem sintética.
Esses pontos são oportunidades de aprimoramento das exportações futuras.

A mantenedora verificou visualmente a ausência de opção de upload na
interface pública. Essa verificação não substitui um teste completo de
segurança dos mecanismos de upload. Os resultados não constituem avaliação
independente do Isolation Forest, confirmação de ataques ou validação em produção.
A avaliação dos riscos residuais permanece pendente.

### Documentação de referência

- [README](README.md)
- [Master Plan](MASTER_PLAN.md)
- [Technology Roadmap](docs/ROADMAP.md)
- [Scientific Evaluation](docs/EVALUATION.md)
- [Model Card](docs/MODEL_CARD.md)
- [Risk Matrix](docs/RISK_MATRIX.md)
- [Responsible AI Policy](docs/RESPONSIBLE_AI_POLICY.md)
- [Dataset experimental](data/evaluation_scenarios.json)
- [Baseline científica](reports/evaluation_baseline_v1.0.0.json)
- [Security Policy](SECURITY.md)

## [3.3.0] — Community

Versão anterior utilizada como referência experimental e funcional durante
a preparação da versão 3.4.0.

### Funcionalidades de referência

- Motor de detecção de eventos baseado em regras.
- Detecção de possíveis ataques de força bruta e Password Spraying.
- Identificação de alterações suspeitas em ambientes OT.
- Processamento de notificações de malware.
- Pontuação experimental de anomalias com Isolation Forest.
- Dashboard interativo em Streamlit.
- Histórico das etapas de processamento.
- Exportação de relatórios JSON.
- Orientações de triagem SOC N1.
- Restrições de upload na demonstração pública.
- Testes automatizados e auditoria de dependências.

### Demonstração funcional

| Indicador | Resultado |
|---|---:|
| Eventos válidos | 12 |
| Alertas | 4 |
| Alertas de severidade alta | 3 |
| Alertas de severidade média | 1 |
| Alertas pontuados pela IA | 4 |
| Anomalias experimentais | 2 |
| Orientações de triagem | 4 |
| Etapas de processamento | 11 |

Resultados observados na demonstração sintética v3.3.0 durante a revisão
pré-lançamento da versão 3.4.0. Esses resultados não representam validação
operacional em ambientes de produção.

## Versões anteriores

O histórico das versões anteriores permanece disponível nos commits, notebooks,
tags e releases existentes no repositório, conforme sua disponibilidade.

- [Histórico de commits](https://github.com/Janice977/cybershield-ai/commits/main/)
- [GitHub Releases](https://github.com/Janice977/cybershield-ai/releases)

## Evolução planejada

### v3.5.0 — Explainable AI & SOC Analytics

- Inteligência artificial explicável.
- Avaliação independente do Isolation Forest.
- Aprimoramento da qualidade da detecção.
- Investigação e redução de falsos positivos e negativos.
- Enriquecimento contextual dos alertas.
- Revisão do mapeamento MITRE ATT&CK.
- Exportação de relatórios CSV.
- Estudo de aprimoramento dos relatórios JSON, incluindo pontuações individuais
  da IA, explicações e identificação explícita da origem dos dados.

### v3.6.0 — Incident Response & Privacy

- Gestão local de casos e incidentes.
- Playbooks defensivos.
- Trilhas de auditoria.
- Gestão de evidências.
- Minimização e proteção de dados.
- Controles de acesso.

### v4.0.0 — Cyber Threat Intelligence & Adaptive RAG

- Inteligência de ameaças.
- Adaptive RAG aplicado à defesa cibernética.
- Integração opcional com modelos de linguagem locais.
- Respostas fundamentadas em evidências.
- Guardrails e governança de IA generativa.

As funcionalidades planejadas estão sujeitas à avaliação técnica,
disponibilidade de recursos, testes e revisão de riscos.
Consulte o [Roadmap tecnológico](docs/ROADMAP.md).

## Compromisso com a transparência

O CyberShield AI mantém o compromisso de preservar resultados experimentais,
documentar alterações relevantes, reconhecer limitações técnicas, não ocultar
resultados desfavoráveis, distinguir funcionalidades implementadas e planejadas,
preservar a rastreabilidade das versões e priorizar segurança, privacidade e
supervisão humana.

O projeto permanece experimental, educacional, colaborativo e exclusivamente
defensivo.

---

**CyberShield AI Community**

*Intelligent Defense. Responsible AI. Trusted Governance.*

**Licença:** MIT

**Criadora e mantenedora:** Janice Lira dos Santos
