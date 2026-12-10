
# 🛡️ CyberShield AI — Changelog

**Version History & Technical Evolution**

Este documento registra as principais alterações,
melhorias, correções, controles de segurança e entregas
de governança do CyberShield AI Community.

O projeto adota os princípios de versionamento semântico
(Semantic Versioning) e mantém um histórico transparente
de sua evolução tecnológica.

Referências:

- https://keepachangelog.com/en/1.1.0/
- https://semver.org/

## [Unreleased]

### v3.4.0 — Security, Governance & Quality Foundation

**Status:** Em preparação para lançamento.

Esta versão consolida os fundamentos de segurança,
qualidade de software, pesquisa científica,
rastreabilidade e governança de inteligência artificial.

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

- Módulo de cálculo de métricas de detecção.
- Matriz de confusão.
- Cálculo de Accuracy.
- Cálculo de Precision.
- Cálculo de Recall.
- Cálculo de F1-Score.
- Cálculo da taxa de falsos positivos.
- Cálculo da taxa de falsos negativos.
- Dataset sintético rotulado e versionado.
- Avaliação individual por regra de detecção.
- Avaliação experimental por cenário.
- Geração automatizada de relatórios JSON.
- Registro SHA-256 do dataset.
- Verificação automatizada da reprodutibilidade.
- Preservação da baseline científica v1.0.0.
- Workflow de avaliação científica no GitHub Actions.

#### Segurança e DevSecOps

- Análise estática de segurança com Bandit SAST.
- Critérios automatizados de segurança.
- Geração de relatórios de análise estática.
- Preservação dos relatórios como artefatos do workflow.

#### Governança e IA responsável

- Model Card do Isolation Forest.
- Matriz preliminar de gestão de riscos.
- Documentação de controles de segurança e governança.
- Política de Inteligência Artificial Responsável.
- Documentação da metodologia de avaliação científica.
- Critérios de transparência e integridade científica.

### Changed — Alterado

- Aprimoramento da correlação temporal de eventos.
- Aprimoramento da rastreabilidade do processamento.
- Diferenciação entre registros inválidos e duplicados.
- Atualização das versões das GitHub Actions.
- Revisão das permissões dos workflows.
- Revisão das automações de qualidade e segurança.
- Atualização da documentação principal README.md.
- Atualização do planejamento tecnológico ROADMAP.md.
- Ampliação da documentação sobre limitações da IA.
- Fortalecimento dos princípios de supervisão humana.

### Fixed — Corrigido

- Instabilidade dos identificadores de alertas.
- Inconsistências identificadas durante os testes
  de correlação de eventos.
- Tratamento de registros duplicados idênticos,
  preservando registros conflitantes.
- Contabilização de registros descartados no histórico
  de processamento.
- Problemas identificados durante a ampliação
  dos testes automatizados.

### Security — Segurança

- Implementação de análise estática com Bandit.
- Bloqueio do workflow diante de ocorrências
  de severidade média ou alta.
- Verificação de erros durante a análise estática.
- Manutenção da auditoria automatizada de dependências.
- Permissões restritas nas automações.
- Preservação das restrições de upload público.
- Orientações de proteção de dados e privacidade.
- Documentação dos riscos associados ao modelo de IA.

## Evidências técnicas pré-lançamento

Resultados registrados em 10/12/2026.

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

Referência técnica:

- Commit: c92c106
- Workflow de testes: execução #59
- Workflow Bandit: execução #14
- Workflow de avaliação científica: execução #20

As 140 execuções correspondem a 70 testes executados
em duas versões do Python.

Os resultados referem-se às execuções indicadas,
anteriores à publicação da versão 3.4.0.

A ausência de ocorrências no Bandit não garante
ausência absoluta de vulnerabilidades.

## Baseline científica preservada

Dataset experimental: v1.0.0.

Motor de referência: v3.3.0.

Unidade de avaliação: cenário e respectiva regra-alvo.

| Métrica | Resultado |
|---|---:|
| Verdadeiros positivos | 4 |
| Verdadeiros negativos | 4 |
| Falsos positivos | 4 |
| Falsos negativos | 4 |
| Accuracy | 50% |
| Precision | 50% |
| Recall | 50% |
| F1-Score | 50% |
| Taxa de falsos positivos | 50% |
| Taxa de falsos negativos | 50% |

O dataset foi intencionalmente construído com cenários
sintéticos desafiadores, incluindo telemetria incompleta,
atividades legítimas semelhantes a ataques
e informações incorretas.

Os resultados constituem uma referência experimental,
não uma estimativa de eficácia em ambientes reais.

A avaliação contempla o motor de regras,
não o desempenho do Isolation Forest.

A baseline histórica deverá permanecer preservada
para futuras comparações.

## Documentação de referência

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

Versão anterior utilizada como referência experimental
e funcional durante a preparação da versão 3.4.0.

### Funcionalidades de referência

- Motor de detecção de eventos baseado em regras.
- Detecção de possíveis ataques de força bruta.
- Detecção de possíveis ataques de Password Spraying.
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

Resultados observados na demonstração sintética
durante a revisão pré-lançamento da versão 3.4.0.

Esses resultados não representam validação operacional
em ambientes de produção.

## Versões anteriores

O histórico das versões anteriores permanece disponível
nos commits, notebooks, tags e releases existentes
no repositório, conforme sua disponibilidade.

- [Histórico de commits](https://github.com/Janice977/cybershield-ai/commits/main/)
- [GitHub Releases](https://github.com/Janice977/cybershield-ai/releases)

## Evolução planejada

### v3.5.0 — Explainable AI & SOC Analytics

- Inteligência artificial explicável.
- Avaliação independente do Isolation Forest.
- Aprimoramento da qualidade da detecção.
- Redução de falsos positivos e negativos.
- Enriquecimento contextual dos alertas.
- Revisão do mapeamento MITRE ATT&CK.
- Exportação de relatórios CSV.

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

As funcionalidades planejadas estão sujeitas
à avaliação técnica, disponibilidade de recursos,
testes e revisão de riscos.

## Compromisso com a transparência

O CyberShield AI mantém o compromisso de:

- Preservar resultados experimentais.
- Documentar alterações relevantes.
- Reconhecer limitações técnicas.
- Não ocultar resultados desfavoráveis.
- Distinguir funcionalidades implementadas e planejadas.
- Preservar a rastreabilidade das versões.
- Priorizar segurança, privacidade e supervisão humana.

O projeto permanece experimental, educacional,
colaborativo e exclusivamente defensivo.

---

**CyberShield AI Community**

*Intelligent Defense. Responsible AI. Trusted Governance.*

**Licença:** MIT

**Criadora e mantenedora:** Janice Lira dos Santos
