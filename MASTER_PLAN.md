# CyberShield AI — Plano Diretor Estratégico e Tecnológico

**Horizonte:** 2027–2030 | **Preparação:** dezembro de 2026  
**Versão:** 1.0 — proposta consolidada para revisão e publicação  
**Data:** 2 de dezembro de 2026  
**Governança:** fundadora e mantenedora principal do projeto  
**Estado:** 20 decisões estratégicas aprovadas; implementação e auditoria técnica pendentes de verificação.

## 1. Identidade e propósito

**Missão:** democratizar a defesa cibernética por meio de inteligência artificial explicável, segura e responsável.

**Visão:** evoluir de um projeto de portfólio e laboratório SOC para uma plataforma colaborativa de pesquisa, inovação e defesa cibernética, com sustentabilidade financeira e potencial de reconhecimento internacional.

**Princípios:** segurança e privacidade desde a concepção, supervisão humana, transparência, rastreabilidade, código aberto, responsabilidade e melhoria contínua.

**Público inicial:** analistas SOC N1/N2 e estudantes; pequenas e médias empresas após validação em ambiente controlado. Profissionais de GRC, DPO, pesquisadores e organizações públicas integram o horizonte de expansão.

## 2. Registro das 20 decisões estratégicas

| ID | Escolha | Decisão aprovada |
|---|---|---|
| D01 | E | Portfólio, ferramenta SOC, comunidade Open Source e produto comercial por etapas. |
| D02 | F | Diferenciação por IA explicável, segurança, privacidade e governança. |
| D03 | F | Públicos múltiplos com adoção progressiva, priorizando SOC, estudantes e PMEs. |
| D04 | D | Autonomia progressiva e controlada, com supervisão humana. |
| D05 | F | Integração modular de logs, eventos de rede, autenticação, CTI, SIEM e EDR. |
| D06 | E | Detecção híbrida: regras, ML, IA generativa e UEBA. |
| D07 | E | Priorização de alertas com severidade, risco, contexto e comportamento. |
| D08 | E | Governança integrada de segurança, privacidade, IA e riscos. |
| D09 | E | Defesa em profundidade, DevSecOps, Zero Trust e segurança de IA. |
| D10 | E | Validação integrada com métricas, simulações e avaliação independente. |
| D11 | E | Arquitetura modular com evolução para APIs, containers e escalabilidade. |
| D12 | E | CTI integrada, fontes verificáveis e evolução futura para Adaptive RAG. |
| D13 | E | Gestão de incidentes, playbooks e automação sob controle humano. |
| D14 | E | Ecossistema Open Source colaborativo, com governança de contribuições. |
| D15 | E | Sustentabilidade híbrida: núcleo aberto, serviços, patrocínio e futura oferta empresarial. |
| D16 | E | Reconhecimento profissional, científico e internacional; documentação bilíngue. |
| D17 | E | Melhoria contínua, DevSecOps, MLOps/LLMOps e atualização validada. |
| D18 | E | Continuidade, recuperação de desastres e resiliência integrada. |
| D19 | E | IA responsável, explicável, auditável e centrada na responsabilidade humana. |
| D20 | E | Plano Diretor integrado com roadmap, backlog, métricas e critérios de validação. |

## 3. Escopo inicial e arquitetura de referência

O MVP deve concentrar-se em um fluxo SOC defensivo, local e reproduzível, com dados sintéticos ou autorizados. A arquitetura abaixo é um alvo conceitual, não uma descrição auditada do código atual.

```mermaid
flowchart TD
 A[Eventos simulados ou autorizados] --> B[Validação e normalização]
 B --> C[Regras de segurança e detecção de anomalias]
 C --> D[Correlação e priorização de alertas]
 D --> E[Dashboard e evidências explicáveis]
 E --> F[Revisão humana e registro de decisão]
 F --> G[Relatório e melhoria contínua]
```

**MVP:** importação de dados, validação de entrada, regras, detecção de anomalias quando disponível, classificação e justificativa dos alertas, revisão humana, testes e documentação.

**Fora do MVP:** bloqueios automáticos em produção, ingestão de dados corporativos sensíveis na demonstração pública, SaaS multi-tenant, integrações em larga escala, Adaptive RAG e agentes autônomos. Esses itens exigem avaliação adicional.

**Tecnologias candidatas:** Python, Streamlit, scikit-learn e Pytest; FastAPI, Docker, PostgreSQL, Wazuh e OpenTelemetry apenas quando a necessidade estiver demonstrada. Reutilizar componentes existentes e evitar duplicidade.

## 4. Roadmap e critérios de avanço

| Período | Foco | Entregáveis e condição de avanço |
|---|---|---|
| Dezembro de 2026 – início de 2027 | Diagnóstico e consolidação | Inventário do repositório, instalação reproduzível, backlog priorizado, testes essenciais e avaliação de riscos. |
| 2027 | Evolução técnica | MVP validado; módulos CTI e incidentes; experimento Adaptive RAG com fontes verificáveis, se houver capacidade. Avançar somente após validação do núcleo. |
| 2028 | Comunidade e pesquisa | Documentação bilíngue, contribuição governada, validação externa e pilotos autorizados. |
| 2029 | Maturidade empresarial | Avaliação de escalabilidade, isolamento, acesso, continuidade, custos e demanda comercial. |
| 2030 | Sustentabilidade e expansão | Avaliação de serviços pagos, parcerias, pesquisa e alcance internacional, condicionada a evidências e recursos. |

Datas são horizontes indicativos, não compromissos de entrega. Cada etapa depende de qualidade, capacidade de manutenção, segurança e recursos.

## 5. Backlog inicial — primeiros 30 dias de trabalho

| ID | Prioridade | Atividade | Critério de aceite |
|---|---|---|---|
| CS-001 | P0 | Auditar o repositório e a demonstração | Inventário de arquivos, módulos, dependências, testes, licença e lacunas, com referência ao commit analisado. |
| CS-002 | P0 | Reproduzir instalação e execução | Instruções verificadas em ambiente limpo; erros e pré-requisitos documentados. |
| CS-003 | P0 | Definir escopo e modelo de ameaças | Fluxo de dados, limites de confiança, ameaças e controles documentados; sem dados reais na demo pública. |
| CS-004 | P0 | Verificar segurança do código | Análise de dependências e segredos; riscos encontrados registrados e tratados ou justificados. |
| CS-005 | P0 | Consolidar testes essenciais | Testes para entradas válidas/inválidas, regras, severidade, evidências e falhas; execução automatizada. |
| CS-006 | P1 | Criar dataset de avaliação versionado | Cenários benignos e maliciosos simulados, rótulos, origem e metodologia registrados; separar treino e teste. |
| CS-007 | P1 | Validar detecção e explicabilidade | Relatório com baseline, matriz de confusão, erros e limitações; justificativas vinculadas às evidências. |
| CS-008 | P1 | Formalizar governança e colaboração | Revisar documentos existentes; publicar apenas os faltantes ou atualizar os necessários. |
| CS-009 | P1 | Publicar release de demonstração | Versão identificada, instruções, changelog, evidências de testes e limitações explícitas. |
| CS-010 | P2 | Planejar primeiro módulo CTI | Mapeamento inicial MITRE ATT&CK com fontes e versões registradas, sem alegar cobertura não testada. |

**Sequência sugerida:** semana 1: CS-001 a CS-003; semana 2: CS-004 e CS-005; semana 3: CS-006 e CS-007; semana 4: CS-008 e CS-009, se os critérios anteriores forem atendidos. CS-010 pode entrar no ciclo seguinte.

## 6. Indicadores e metodologia de avaliação

| Indicador | Meta preliminar | Método |
|---|---|---|
| Precision | ≥ 90% | TP/(TP+FP) no conjunto de teste reservado. |
| Recall | ≥ 90% | TP/(TP+FN) no mesmo conjunto. |
| F1 | ≥ 0,90 | Média harmônica entre Precision e Recall. |
| FPR | ≤ 5% | FP/(FP+TN), com população e cenário definidos. |
| Cobertura de testes | ≥ 85% | Cobertura de código no escopo declarado; não substitui qualidade dos testes. |
| Rastreabilidade de alertas | 100% | Identificador, evidência, versão da regra/modelo e decisão registrada quando aplicável. |
| MTTD / MTTR | Definir baseline | Medição em simulações com início e fim claramente definidos. |
| RTO / RPO | 4 h / 24 h, indicativos | Teste de restauração após análise de impacto, quando houver persistência e serviço operacional. |

Metas não são resultados comprovados. Documentar tamanho e distribuição do dataset, prevalência de ameaças, versões, condições de teste, resultados por cenário e limitações. Pontuação de risco de 0 a 100 não equivale a probabilidade sem calibração específica.

## 7. Governança, segurança e privacidade

Priorizar NIST CSF 2.0, CIS Controls, LGPD e NIST AI RMF como referências iniciais; mapear ISO/IEC 27001, 27701, 42001, 23894, ISO 31000, COBIT, ISO 22301 e ISO/IEC 27035 conforme relevância e evolução. O mapeamento não representa certificação nem conformidade jurídica comprovada.

Controles mínimos: validação de dados, gestão de segredos, dependências verificadas, controle de acesso quando aplicável, revisão de código, trilhas de auditoria, minimização de dados, documentação de modelos, testes de segurança e recuperação. Não enviar logs pessoais ou segredos a serviços externos sem avaliação e autorização. IA generativa futura deverá tratar logs e conteúdo recuperado como dados não confiáveis, citar fontes, explicitar incerteza e não executar ações críticas sem autorização.

## 8. Registro inicial de riscos

| Risco | Prioridade inicial | Tratamento |
|---|---|---|
| Escopo excessivo e manutenção inviável | Alta | Limitar MVP e condicionar expansão aos critérios de aceite. |
| Falsos positivos e negativos | Alta | Dataset independente, métricas por cenário, calibração e revisão humana. |
| Vazamento de dados ou credenciais | Alta | Dados sintéticos na demo, minimização, secret scanning, controle de acesso. |
| Dependências vulneráveis | Alta | Inventário, verificações automatizadas e atualização testada. |
| Alucinações, prompt injection e manipulação de modelos | Alta quando IA generativa for incorporada | Isolar conteúdo não confiável, validar saídas e fontes, restringir ações. |
| Falha de recuperação | Média | Backups e testes de restauração conforme impacto. |
| Uso indevido de código ou conflito de licença | Média | Verificar licença e dependências; governança de contribuições. |
| Ausência de demanda ou recursos financeiros | Média | Validar usuários e custos antes de investir em versão empresarial. |

Reavaliar probabilidade, impacto e responsáveis após a auditoria inicial.

## 9. Documentação e comunidade

Revisar o que existe antes de criar novos arquivos. Priorizar `README.md`, `LICENSE`, `SECURITY.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `MASTER_PLAN.md`, `ROADMAP.md`, `ARCHITECTURE.md`, `RISK_REGISTER.md` e `CHANGELOG.md`. Adicionar `RESPONSIBLE_AI.md`, Model Cards, `GOVERNANCE.md`, `CITATION.cff`, `BUSINESS_PLAN.md`, `RESEARCH_PLAN.md` e documentação de continuidade quando pertinentes.

A fundadora mantém a direção estratégica; contribuições passam por revisão e testes. A licença deverá ser confirmada antes de alterar termos de uso ou elaborar um modelo Open Core. Não presumir cessão de direitos de colaboradores.

## 10. Sustentabilidade e reconhecimento

Manter núcleo comunitário aberto conforme licença adotada. Avaliar patrocínios, fomento científico, capacitação, serviços especializados e eventual oferta empresarial. Nenhuma receita ou parceria está garantida. Antes da comercialização, validar demanda, obrigações jurídicas, custos e segurança operacional.

Divulgar demonstrações reproduzíveis no GitHub e LinkedIn, preparar documentação em português e inglês e considerar artigo científico ou projeto de mestrado sobre detecção híbrida explicável. Não divulgar resultados não medidos nem afirmar certificação inexistente.

## 11. Revisão e próximos passos

- Revisar o backlog semanalmente e o roadmap trimestralmente; ajustar a cadência à capacidade real de manutenção.
- Registrar decisões relevantes e vincular entregas a issues, commits e releases.
- Separar o estado atual verificado das funcionalidades planejadas.
- Iniciar pelo item CS-001, antes de criar novos módulos ou alterar a arquitetura.

**Limitação desta versão:** consolida as escolhas da entrevista estratégica, mas não inclui auditoria nova do código-fonte, verificação da demonstração, métricas reais ou confirmação da licença. As prioridades, metas, prazos e critérios de aceite são propostas operacionais derivadas das decisões, sujeitas à revisão da mantenedora.
