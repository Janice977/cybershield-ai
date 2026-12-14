# 🛡️ CyberShield AI — Technology Roadmap

**Strategic & Technology Roadmap 2027–2030**

## 1. Visão estratégica

O CyberShield AI é um projeto brasileiro Open Source
de pesquisa, desenvolvimento e inovação em cibersegurança,
inteligência artificial, privacidade e governança.

Sua evolução é orientada pelo
[Plano Diretor Estratégico e Tecnológico](../MASTER_PLAN.md).

O projeto busca integrar segurança defensiva,
qualidade de software, pesquisa experimental,
responsabilidade tecnológica e colaboração acadêmica.

### Pilares estratégicos

- Segurança Cibernética e Blue Team.
- Inteligência Artificial Responsável.
- DevSecOps e qualidade de software.
- Governança, Riscos e Compliance.
- Privacidade e Proteção de Dados.
- Pesquisa científica e reprodutibilidade.
- Desenvolvimento Open Source.
- Colaboração acadêmica e profissional.

## 2. Referência funcional — v3.3.0 Community

**Status: demonstração validada antes do lançamento da v3.4.0.**

### Funcionalidades existentes

- Detecção de eventos suspeitos baseada em regras.
- Identificação de possíveis ataques de força bruta.
- Identificação de Password Spraying.
- Análise de eventos simulados de segurança industrial (OT).
- Processamento de notificações de malware.
- Pontuação experimental de anomalias com Isolation Forest.
- Dashboard interativo em Streamlit.
- Exportação de relatórios JSON.
- Histórico das etapas de processamento.
- Recomendações defensivas para analistas SOC N1.
- Testes automatizados.
- Auditoria de dependências.
- Restrições de upload na demonstração pública.
- Orientações para supervisão humana.

### Demonstração funcional validada

| Indicador | Resultado |
|---|---:|
| Eventos válidos | 12 |
| Eventos inválidos | 0 |
| Eventos duplicados | 0 |
| Alertas gerados | 4 |
| Alertas de severidade alta | 3 |
| Alertas pontuados pela IA | 4 |
| Anomalias experimentais | 2 |
| Orientações de triagem | 4 |
| Etapas de processamento | 11 |

Os resultados referem-se à demonstração sintética
da versão 3.3.0 e não representam validação
de eficácia em ambientes de produção.

## 3. v3.4.0 — Security, Governance & Quality Foundation

**Status: publicada oficialmente em 11/12/2026, com demonstração sintética
validada no Streamlit. Projeto experimental e educacional.**

- [Release oficial v3.4.0](https://github.com/Janice977/cybershield-ai/releases/tag/v3.4.0).
- [Tag v3.4.0](https://github.com/Janice977/cybershield-ai/tree/v3.4.0).
- [Commit de lançamento `b02dc4b`](https://github.com/Janice977/cybershield-ai/commit/b02dc4b1d176ad7d0995f4b14982a2fe98b56705), com assinatura verificada pelo GitHub.
- [Demonstração pública](https://cybershield-ai-community.streamlit.app/).

A publicação oficial identifica uma versão do projeto, não sua prontidão
para uso em produção.

### 3.1. Engenharia e qualidade de software

- [x] Publicação do MASTER_PLAN.md.
- [x] Atualização do ROADMAP.md na branch de lançamento.
- [x] Implementação de identificadores determinísticos SHA-256.
- [x] Aprimoramento da correlação de eventos.
- [x] Deduplicação conservadora de registros.
- [x] Contabilização de eventos válidos, inválidos e duplicados.
- [x] Aprimoramento da rastreabilidade do processamento.
- [x] Ampliação dos testes automatizados.
- [x] Validação dos testes em Python 3.11 e 3.12.

### 3.2. Pesquisa e avaliação científica

- [x] Implementação de métricas de avaliação.
- [x] Criação de dataset sintético rotulado e versionado.
- [x] Avaliação experimental de falsos positivos.
- [x] Avaliação experimental de falsos negativos.
- [x] Geração automatizada de relatórios científicos.
- [x] Registro SHA-256 do dataset.
- [x] Automação da avaliação pelo GitHub Actions.
- [x] Verificação de reprodutibilidade no workflow.
- [x] Preservação da baseline experimental.
- [x] Documentação da metodologia científica.

### 3.3. Segurança e DevSecOps

- [x] Implementação de análise estática com Bandit SAST.
- [x] Implementação de critérios de segurança automatizados.
- [x] Revisão da auditoria de dependências.
- [x] Atualização das versões das GitHub Actions.
- [x] Aplicação de permissões restritas nos workflows.
- [x] Preservação das restrições de upload público.
- [x] Auditoria manual de dependências com pip-audit na branch de lançamento
  (execução #9, commit `3bc9037`).

### 3.4. Governança e Inteligência Artificial Responsável

- [x] Documentação do modelo de Machine Learning.
- [x] Publicação do Model Card do Isolation Forest.
- [x] Elaboração da matriz preliminar de riscos.
- [x] Documentação dos controles de segurança e governança.
- [x] Elaboração da Política de Inteligência Artificial Responsável.
- [x] Documentação das limitações do modelo experimental.
- [x] Formalização dos princípios de supervisão humana.
- [ ] Avaliação dos riscos residuais.
- [ ] Validação independente do desempenho do Isolation Forest.

A avaliação independente da IA e dos riscos residuais
permanece como trabalho futuro, não como entrega
concluída desta versão.

### 3.5. Evidências técnicas de lançamento

Resultados históricos registrados em 10/12/2026, no commit `c92c106`
(testes #59, Bandit #14 e avaliação científica #20):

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
| Eventos no dataset científico | 36 |
| Regras avaliadas | 4 |
| Riscos documentados | 20 |
| Controles registrados | 20 |
| Vetores sintéticos de referência da IA | 500 |
| Características utilizadas pela IA | 5 |

As 140 execuções correspondem a 70 testes executados
em duas versões do Python.

Em 11/12/2026, o PR #24 apresentou quatro checks aprovados após o commit
`4e56477` e novamente após o commit final `83f6ab1`, sem conflitos
com a branch main.

| Controle | Resultado registrado |
|---|---|
| Testes Python 3.11 | Aprovado |
| Testes Python 3.12 | Aprovado |
| Bandit SAST | Aprovado |
| Avaliação científica | Aprovado |
| Auditoria manual de dependências #9 | Aprovado — nenhuma vulnerabilidade conhecida encontrada |

Referências: [PR #24](https://github.com/Janice977/cybershield-ai/pull/24) e
[auditoria #9](https://github.com/Janice977/cybershield-ai/actions/runs/48845927951).
A auditoria #9 executou `python -m pip_audit -r requirements.txt` no commit
`3bc9037` e retornou `No known vulnerabilities found`. Esse commit antecede
as atualizações documentais finais.

Após a integração do PR #24, os seguintes workflows foram aprovados no
commit de lançamento `b02dc4b`, em 11/12/2026:

| Workflow | Execução | Resultado |
|---|---:|---|
| Testes Python 3.11 e 3.12 | 73 | Aprovado |
| Bandit SAST | 28 | Aprovado |
| Avaliação científica | 34 | Aprovado |

[Histórico de execuções da branch main](https://github.com/Janice977/cybershield-ai/actions?query=branch%3Amain).
A auditoria de dependências registrada acima é pré-merge; não corresponde
a uma nova execução no commit de lançamento.

Os resultados do Bandit e do pip-audit se limitam ao escopo, ambiente e
momento das respectivas execuções. Não garantem ausência absoluta de
vulnerabilidades nem certificação de segurança. A aprovação dos testes
não demonstra cobertura integral do código.

### 3.6. Baseline científica

Dataset experimental: v1.0.0.

Motor de referência: v3.3.0. Motor de pré-lançamento: v3.4.0 (avaliação #28).
Unidade de avaliação: cenário e respectiva regra-alvo.
Parâmetros: janela de 10 minutos, limiar de 5 falhas e 4 contas por origem.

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

SHA-256 do dataset v1.0.0:

```text
21a649fece5acdd931d4170c758d957140d4fb8d8e0d6a07a83d0fe787597c37
```

A comparação dos arquivos JSON da baseline e da avaliação #28 confirmou
identidade byte a byte após normalizar exclusivamente `engine_version` em
memória, preservando os resultados dos 16 cenários e das quatro regras.
O dataset recebido também teve seu SHA-256 recalculado e confirmado.
Nenhum arquivo de evidência original foi modificado. Essa comparação não
representa nova execução independente do motor.

A avaliação utiliza cenários sintéticos intencionalmente desafiadores,
construídos com conhecimento das regras, incluindo atividades legítimas
semelhantes a ataques, telemetria incompleta e informações incorretas.
Não constitui amostra independente ou representativa de ambientes reais.

A baseline estabelece uma referência histórica
para experimentos futuros.

Os resultados não constituem estimativas
generalizáveis de eficácia operacional.

A avaliação contempla a regra-alvo de cada cenário, não o desempenho
do Isolation Forest nem todos os efeitos entre regras.

A baseline original deverá permanecer preservada.
Novas avaliações deverão utilizar relatórios
e datasets devidamente identificados e versionados.

### 3.7. Documentação técnica

| Documento | Finalidade |
|---|---|
| [README](../README.md) | Apresentação e instruções de uso |
| [CHANGELOG](../CHANGELOG.md) | Histórico das alterações e evidências |
| [Master Plan](../MASTER_PLAN.md) | Planejamento estratégico |
| [Scientific Evaluation](EVALUATION.md) | Metodologia experimental |
| [Model Card](MODEL_CARD.md) | Transparência da IA |
| [Risk Matrix](RISK_MATRIX.md) | Gestão de riscos |
| [Responsible AI Policy](RESPONSIBLE_AI_POLICY.md) | Governança de IA |
| [Baseline científica](../reports/evaluation_baseline_v1.0.0.json) | Referência histórica |
| [Dataset experimental](../data/evaluation_scenarios.json) | Cenários versionados |
| [Security Policy](../SECURITY.md) | Comunicação de vulnerabilidades |

### 3.8. Lançamento e validação pós-publicação

- [x] Validação funcional da demonstração v3.3.0.
- [x] Validação da exportação do histórico de processamento.
- [x] Inspeção dos alertas e das pontuações experimentais.
- [x] Atualização do README.md na branch de lançamento.
- [x] Criação e atualização do CHANGELOG.md na branch de lançamento.
- [x] Revisão dos textos da interface Streamlit.
- [x] Atualização do versionamento para v3.4.0.
- [x] Correção do teste de versionamento.
- [x] Aprovação dos quatro checks no PR #24 após o commit `4e56477`.
- [x] Revisão da avaliação científica #28 após o versionamento.
- [x] Comparação integral dos relatórios científicos recebidos com a baseline.
- [x] Auditoria de dependências #9 aprovada no commit `3bc9037`.
- [x] Revisão documental do README e CHANGELOG antes da integração.
- [x] Confirmação dos quatro checks no commit final `83f6ab1`.
- [x] Integração da branch de lançamento por meio do PR #24.
- [x] Aprovação dos três workflows pós-merge no commit `b02dc4b`.
- [x] Criação da tag v3.4.0 no commit de lançamento.
- [x] Publicação da Release v3.4.0 em 11/12/2026.
- [x] Validação funcional da demonstração Streamlit v3.4.0 após o lançamento.
- [x] Conferência dos dois relatórios JSON exportados pela demonstração.
- [x] Verificação visual da ausência de opção de upload na interface pública.

A Release está publicada. A atualização documental pós-lançamento foi
integrada pelo [PR #25](https://github.com/Janice977/cybershield-ai/pull/25),
com quatro checks aprovados antes do merge. No commit `0c5ac7e` da main,
os workflows de testes (execução 78), Bandit (execução 33) e avaliação
científica (execução 39) foram aprovados. A mantenedora informou a correção
das notas da Release e a exclusão das duas branches integradas da v3.4.0.
A tag de lançamento permanece distinta do commit pós-merge. A revisão
integral de avisos dos workflows não foi comprovada neste registro.

### 3.9. Evidências funcionais pós-lançamento

Resultados observados na demonstração sintética v3.4.0 em 11/12/2026:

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

Os arquivos `cybershield_v340_historico.json` e
`cybershield_v340_relatorio.json` exportados na demonstração foram
conferidos e registram a versão 3.4.0. As contagens de alertas,
severidades e orientações de triagem são consistentes entre eles.
O relatório contém os alertas do motor de regras e não inclui as
pontuações individuais do Isolation Forest; o histórico registra apenas
as contagens agregadas da IA. A identificação explícita da origem
sintética no relatório completo também pode ser aprimorada em versão futura.

A ausência de opção de upload foi verificada visualmente pela mantenedora
na interface pública. Essa verificação não equivale a um teste de segurança
completo dos mecanismos de upload. A demonstração não constitui validação
de eficácia operacional nem reavaliação independente do modelo de IA.

## 4. v3.5.0 — Explainable AI & SOC Analytics

**Status: planejamento técnico e científico iniciado em 14/12/2026.**

A v3.4.0 permanece como versão oficial publicada. Os requisitos abaixo
constituem propostas de trabalho, não funcionalidades já implementadas.
O foco é avaliar e explicar os alertas existentes, melhorar a triagem
SOC e fortalecer a rastreabilidade, sem ampliar prematuramente o escopo.
Utilizar ferramentas gratuitas e componentes Open Source existentes.

### 4.1. Pesquisa e aprimoramento da detecção

- Ampliação dos datasets experimentais.
- Criação de conjuntos de avaliação independentes.
- Aprimoramento da correlação contextual.
- Investigação das causas de falsos positivos e negativos.
- Avaliação comparativa dos resultados com a baseline.
- Análise de sensibilidade dos parâmetros.
- Avaliação de robustez diante de telemetria incompleta.
- Documentação reproduzível dos experimentos.

### 4.2. Inteligência Artificial Explicável

- Avaliação independente do Isolation Forest.
- Comparação experimental de modelos.
- Investigação de técnicas de Explainable AI (XAI).
- Explicações contextualizadas das pontuações.
- Avaliação da estabilidade dos resultados.
- Análise das limitações dos dados de treinamento.
- Estudo de estratégias de monitoramento de model drift.
- Atualização do Model Card.

### 4.3. SOC Analytics

- Classificação contextualizada de riscos.
- Enriquecimento defensivo dos alertas.
- Revisão e ampliação do mapeamento MITRE ATT&CK.
- Diferenciação entre evidências observadas e hipóteses.
- Indicadores experimentais de qualidade da triagem.
- Exportação de relatórios CSV.
- Aprimoramento dos relatórios JSON, incluindo estudo da exportação das
  pontuações individuais da IA, explicações e identificação da origem dos dados.
- Aprimoramento da visualização analítica.

### 4.4. Métricas e critérios científicos

- Accuracy.
- Precision.
- Recall.
- F1-Score.
- False Positive Rate.
- False Negative Rate.
- Matriz de confusão.
- Comparação por regra.
- Comparação entre versões.
- Avaliação de limitações e vieses.

Os conjuntos utilizados para ajustes deverão ser
distinguidos dos conjuntos utilizados para avaliação
independente, reduzindo o risco de conclusões enviesadas.

Nenhuma meta de melhoria deverá ser declarada
como atingida sem resultados experimentais verificáveis.

### 4.5. Backlog priorizado e critérios de aceitação

Os identificadores abaixo são internos ao planejamento desta versão,
não números de Issues ou Pull Requests já criados no GitHub.
P0 indica pré-requisito; P1, entrega prioritária; P2, estudo condicionado
à disponibilidade de recursos e aos resultados das etapas anteriores.

| ID | Prioridade | Entrega proposta | Critério de aceitação |
|---|---|---|---|
| CS35-01 | P0 | Protocolo experimental | Escopo, unidade de avaliação, hipóteses, métricas, parâmetros, separação dos dados e limitações documentados antes dos experimentos. |
| CS35-02 | P0 | Avaliação do Isolation Forest | Conjunto sintético de teste reservado, rótulos definidos sem consultar as previsões do modelo, comparação com referência simples e relatório versionado. |
| CS35-03 | P1 | Explicabilidade local | Explicações vinculadas ao alerta e às cinco características do modelo, com método, referência e limitações documentados; testes de coerência. |
| CS35-04 | P1 | Qualidade do motor de regras | Diagnóstico dos FP e FN históricos, conjunto adicional de teste e comparação com a referência sob condições equivalentes. |
| CS35-05 | P1 | SOC Analytics | Evidências, hipóteses, severidade e orientação de revisão humana diferenciadas; mapeamentos ATT&CK revisados com referências. |
| CS35-06 | P1 | Exportações JSON e CSV | Origem dos dados, versão, IDs, evidências, pontuações e explicações quando disponíveis; compatibilidade e proteção contra fórmulas em CSV testadas. |
| CS35-07 | P1 | Governança | Model Card e matriz de riscos atualizados; riscos residuais avaliados no escopo da versão, com justificativas e pendências registradas. |
| CS35-08 | P0 | Qualidade e lançamento | Testes, análise estática, auditoria de dependências, evidências científicas e documentação revisados; validação da demonstração após publicação. |
| CS35-09 | P2 | Estudos adicionais | Comparação de modelos e estratégias de model drift, somente se houver dados, critérios e recursos adequados. |

### 4.6. Protocolo de avaliação da IA

A avaliação do motor de regras e a avaliação do Isolation Forest são
experimentos distintos. O dataset histórico v1.0.0 do motor de regras
não constitui, por si só, um conjunto independente de teste da IA.

- Registrar a implementação de referência, versões das dependências,
  cinco características, parâmetros, sementes e origem dos dados.
- Definir a unidade de análise da IA como alerta produzido pelo motor
  de regras, distinguindo o rótulo de anomalia do rótulo de ataque.
- Criar cenários sintéticos e rótulos justificados antes de observar as
  pontuações; separar treinamento, desenvolvimento e teste reservado.
- Evitar duplicatas e variantes do mesmo cenário entre conjuntos; manter
  o conjunto reservado fora do ajuste de hiperparâmetros e limiares.
- Avaliar o modelo de referência sem alterar seus parâmetros; documentar
  qualquer alternativa e os ajustes feitos somente no desenvolvimento.
- Registrar a distribuição de classes, resultados por categoria, matriz
  de confusão, Precision, Recall, F1, FPR e FNR; sinalizar métricas
  indefinidas quando seus denominadores forem zero.
- Quando houver ambas as classes e pontuações adequadas, calcular também
  PR-AUC (indicando a definição utilizada) e ROC-AUC, com o sentido da
  pontuação de anomalia explicitado.
- Comparar com uma referência simples, por exemplo, um critério baseado
  na severidade, sob o mesmo conjunto e os mesmos rótulos.
- Gerar relatório com identificador e SHA-256 do dataset, parâmetros,
  versões, resultados, erros e limitações. Documentar a reprodutibilidade.

A independência aqui refere-se à separação dos dados e ao protocolo,
não a uma auditoria ou validação por terceiros. Mesmo um resultado
favorável em dados sintéticos não demonstra eficácia operacional.
A IA não identifica ataques que o motor de regras deixou de alertar.
A pontuação não representa probabilidade de ataque ou risco calibrado.

### 4.7. Explicabilidade, triagem e exportações

Investigar inicialmente explicações por perturbação de características
em relação a uma referência explícita, antes de adotar dependências
adicionais. Perturbações devem respeitar combinações válidas de categorias
e faixas de valores. Registrar a diferença de pontuação, não atribuir
causalidade nem alegar contribuição aditiva sem validação do método.

Critérios de aceitação:

- Vincular explicações e resultados ao identificador estável do alerta.
- Distinguir fatos observados, hipóteses das regras, resultado do modelo
  e recomendações de triagem; manter revisão humana pendente quando aplicável.
- Testar entradas ausentes, casos-limite e estabilidade das explicações
  sob condições equivalentes. Indicar quando a explicação não está disponível.
- Preservar o histórico agregado sem dados brutos ou identificadores
  sensíveis; documentar o esquema e a compatibilidade dos relatórios.
- Registrar a origem sintética de forma explícita na demonstração.
  Exportar pontuação e indicação de anomalia por alerta quando calculadas;
  não inventar valores para resultados ausentes.
- Testar CSV com caracteres de fórmula e dados de entrada não confiáveis.
- Preservar uploads desabilitados na demonstração pública e a ausência de
  ações automáticas críticas. Não adicionar chamadas a APIs externas nesta fase.

### 4.8. Qualidade do motor de regras e metas de pesquisa

Preservar o dataset, a baseline e os relatórios históricos v1.0.0.
Utilizá-los para diagnóstico de erros e regressões, não como prova de
melhoria em amostra independente. Para comparar versões, executar os
motores de referência e candidato sobre o mesmo novo conjunto reservado,
com parâmetros e unidades de avaliação previamente definidos.
Relatar efeitos entre regras separadamente da avaliação por regra-alvo.

O Plano Diretor registra metas preliminares de Precision e Recall >= 90%,
F1 >= 0,90, FPR <= 5% e cobertura de testes >= 85% no escopo declarado.
São referências aspiracionais, não resultados já alcançados nem metas
garantidas para a v3.5.0. Critérios quantitativos de cada experimento
serão definidos no protocolo antes da abertura do conjunto reservado.
Resultados desfavoráveis devem permanecer documentados; eventual não
atingimento das metas exige análise e decisão justificada sobre o escopo.

### 4.9. Sequência de implementação e critérios de lançamento

- [ ] 11.1 — Integrar o planejamento e definir o protocolo experimental.
- [ ] 11.2 — Criar os conjuntos de avaliação e avaliar o Isolation Forest.
- [ ] 11.3 — Implementar e testar explicações experimentais.
- [ ] 11.4 — Investigar erros das regras e avaliar alterações propostas.
- [ ] 11.5 — Aprimorar triagem e análise SOC.
- [ ] 11.6 — Implementar e testar as exportações e a rastreabilidade.
- [ ] 11.7 — Atualizar governança, avaliar riscos residuais e revisar controles.
- [ ] 11.8 — Consolidar testes, documentação e evidências de lançamento.

Cada alteração deverá ser revisada em Pull Request, com testes em Python
3.11 e 3.12, Bandit e avaliação científica conforme os workflows do
projeto. A auditoria de dependências deverá ser executada antes do
lançamento. Falhas, riscos não tratados e resultados científicos
insuficientes devem ser analisados antes de decidir pelo avanço.
A versão oficial somente será alterada na preparação do lançamento,
após revisão dos critérios e evidências. A validação pública continuará
restrita a dados sintéticos. CTI, Adaptive RAG, gestão persistente de
casos e ações autônomas não integram o escopo imediato desta versão.

## 5. v3.6.0 — Incident Response & Privacy

**Status: planejada.**

### 5.1. Gestão de incidentes

- Gestão local de casos e incidentes.
- Playbooks defensivos de segurança.
- Registro de decisões de triagem.
- Trilhas de auditoria.
- Gestão de evidências.
- Registro do ciclo de vida dos incidentes.
- Indicadores operacionais SOC.
- Apoio à escalada de incidentes para revisão humana.

### 5.2. Privacidade e proteção de dados

- Minimização de dados.
- Anonimização, quando aplicável e tecnicamente viável.
- Pseudonimização.
- Controle de retenção de registros.
- Classificação de informações.
- Avaliação de requisitos de privacidade e LGPD.
- Documentação dos riscos de tratamento de dados.
- Proteção dos relatórios exportados.

### 5.3. Segurança operacional

- Controles de acesso.
- Avaliação de requisitos de autenticação.
- Segregação de responsabilidades.
- Proteção das evidências.
- Avaliação de riscos residuais.
- Revisão dos controles de segurança e privacidade.

As funcionalidades deverão preservar o caráter
defensivo do projeto e a supervisão humana.

## 6. v4.0.0 — Cyber Threat Intelligence & Adaptive RAG

**Status: evolução futura.**

### 6.1. Cyber Threat Intelligence

- Integração com fontes autorizadas de inteligência.
- Enriquecimento contextual dos alertas.
- Avaliação da qualidade das fontes.
- Correlação defensiva de indicadores de comprometimento.
- Rastreabilidade das informações utilizadas.
- Revisão da confiabilidade das evidências.

### 6.2. Adaptive RAG

- Pesquisa sobre Retrieval-Augmented Generation.
- Adaptive RAG aplicado à defesa cibernética.
- Integração opcional com modelos de linguagem locais.
- Recuperação de informações de fontes autorizadas.
- Respostas fundamentadas em evidências verificáveis.
- Referências às fontes consultadas.
- Avaliação experimental da qualidade das respostas.

### 6.3. Segurança de modelos generativos

- Mitigação de alucinações.
- Mitigação de Prompt Injection.
- Guardrails de segurança.
- Proteção de dados sensíveis.
- Avaliação de respostas incorretas ou inseguras.
- Supervisão humana.
- Governança dos modelos de inteligência artificial.
- Registro das limitações e riscos associados.

A integração de modelos generativos deverá ser
precedida por avaliação de segurança, privacidade,
qualidade das fontes e riscos associados.

## 7. Evolução tecnológica futura

- Arquitetura modular e APIs.
- Containerização com Docker.
- Conectores SIEM e EDR inicialmente somente leitura.
- Autenticação e autorização.
- Observabilidade e monitoramento.
- MLOps e LLMOps.
- Monitoramento de qualidade de dados.
- Gestão do ciclo de vida dos modelos.
- Avaliação de riscos de terceiros.
- Continuidade operacional.
- Recuperação de desastres.
- Documentação de arquitetura e segurança.
- Casos de segurança OT desenvolvidos com especialistas.

O projeto não deverá executar intervenções diretas
em CLPs ou equipamentos industriais.

## 8. Roadmap estratégico 2027–2030

| Período | Objetivo estratégico |
|---|---|
| 2026 | Consolidação do MVP, segurança, governança e qualidade. |
| 2027 | Expansão tecnológica, XAI e validação científica. |
| 2028 | Fortalecimento da comunidade Open Source e parcerias acadêmicas. |
| 2029 | Desenvolvimento de maturidade empresarial e sustentabilidade. |
| 2030 | Expansão internacional e inovação tecnológica. |

### Objetivos transversais

- Desenvolvimento de pesquisa aplicada.
- Incentivo à colaboração interdisciplinar.
- Aproximação com universidades e pesquisadores.
- Produção de documentação técnica e científica.
- Compartilhamento responsável de conhecimento.
- Fortalecimento da comunidade Open Source.
- Desenvolvimento sustentável do projeto.

Os objetivos estratégicos representam direções
de evolução, não garantias de execução ou resultados.

## 9. Referenciais de segurança e governança

O projeto buscará alinhamento progressivo com:

- NIST Cybersecurity Framework 2.0.
- NIST AI Risk Management Framework.
- CIS Controls.
- MITRE ATT&CK.
- ISO 31000.
- ISO/IEC 27001.
- ISO/IEC 27005.
- ISO/IEC 27701.
- ISO/IEC 42001.
- ISO/IEC 23894.
- ISO 22301.
- LGPD.
- COBIT.

A utilização desses referenciais possui finalidade
orientativa e metodológica.

Não representa certificação, auditoria independente
ou declaração de conformidade integral.

## 10. Critérios de qualidade e lançamento

Cada nova versão deverá considerar:

- Testes funcionais e de segurança.
- Revisão do código-fonte.
- Análise estática de segurança.
- Auditoria de dependências.
- Avaliação de riscos.
- Revisão de requisitos de privacidade.
- Avaliação experimental reproduzível.
- Preservação das evidências históricas.
- Documentação das limitações.
- Rastreabilidade das alterações.
- Atualização do README.
- Atualização do ROADMAP.
- Atualização do CHANGELOG.
- Revisão do versionamento.
- Validação dos workflows.
- Publicação das notas de lançamento.
- Validação funcional após a publicação.

### Critérios de integridade científica

- Não ocultar resultados desfavoráveis.
- Não alterar métricas para simular melhorias.
- Não confundir reprodutibilidade com eficácia.
- Não utilizar dados sintéticos como comprovação
  de desempenho em ambientes reais.
- Preservar versões anteriores dos experimentos.
- Documentar parâmetros, limitações e metodologia.
- Distinguir avaliação das regras e avaliação da IA.

## 11. Compromissos do projeto

- Security by Design.
- Privacy by Design.
- Responsible AI.
- Human-in-the-Loop.
- Explainable AI.
- Scientific Reproducibility.
- Open Source Development.
- Continuous Improvement.
- Transparency and Accountability.

O desenvolvimento será orientado pela responsabilidade
tecnológica, pela segurança defensiva e pelo
reconhecimento transparente das limitações.

## 12. Segurança e limitações

O CyberShield AI permanece um projeto experimental
e educacional até que sua eficácia e segurança
sejam devidamente validadas para outros contextos.

O sistema não substitui analistas SOC, profissionais
de segurança, especialistas OT ou responsáveis
pela proteção de dados.

Nenhum alerta ou pontuação experimental confirma,
isoladamente, a ocorrência de um ataque.

A supervisão humana constitui um requisito de governança
e não uma garantia de controle técnico automatizado.

O projeto não deverá realizar ações críticas
automatizadas sem autorização humana e controles
apropriados.

As funcionalidades futuras, versões e prazos
deste roadmap estão sujeitos à revisão, testes,
disponibilidade de recursos e validação técnica.

---

**CyberShield AI Community**

*Intelligent Defense. Responsible AI. Trusted Governance.*

Defesa inteligente. IA responsável. Governança confiável.

**Licença:** MIT

**Última atualização:** 14/12/2026 (planejamento técnico da v3.5.0)
