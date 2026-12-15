
# CyberShield AI — Risk Management Matrix

## 1. Identificação

| Informação | Descrição |
|---|---|
| Projeto | CyberShield AI Community |
| Autora | Janice Lira dos Santos |
| Documento | Matriz de Gestão de Riscos |
| Versão | 1.1.0 |
| Data da revisão | 15/12/2026 |
| Primeira edição | 10/12/2026 |
| Release oficial vigente | v3.4.0 |
| Revisão documental de destino | v3.5.0 (em desenvolvimento) |
| Classificação | Público |
| Estado | Avaliação preliminar |
| Responsabilidade | Manutenção do projeto |

## 2. Objetivo

Estabelecer um processo documentado de identificação,
análise, avaliação, tratamento e monitoramento dos
riscos associados ao CyberShield AI.

A gestão de riscos busca proteger:

- Confidencialidade.
- Integridade.
- Disponibilidade.
- Privacidade.
- Confiabilidade.
- Rastreabilidade.
- Transparência.
- Segurança e uso responsável da inteligência artificial.

## 3. Referências conceituais

A metodologia considera princípios gerais das seguintes
referências:

- ISO 31000:2018 — Gestão de riscos.
- ISO/IEC 27005:2022 — Gestão de riscos de segurança
  da informação.
- Lei nº 13.709/2018 — Lei Geral de Proteção de Dados
  Pessoais, quando aplicável.

A utilização dessas referências não constitui declaração
de conformidade formal, certificação ou auditoria
independente.

## 4. Escopo

A avaliação abrange:

- Motor de detecção.
- Regras de segurança.
- Modelo experimental Isolation Forest.
- Camada experimental de Explainable AI (XAI), avaliação e apresentação no Streamlit.
- Processamento de eventos.
- Geração e exportação de relatórios.
- Interface da aplicação.
- Dependências Python.
- Repositório GitHub.
- Workflows de integração contínua.
- Dados sintéticos e dados autorizados.
- Documentação técnica e científica.

O projeto permanece educacional e experimental,
sem validação para ambientes críticos de produção.

## 5. Metodologia de avaliação

O processo contempla:

1. Identificar ativos e objetivos.
2. Identificar ameaças e vulnerabilidades.
3. Descrever os eventos de risco.
4. Avaliar probabilidade e impacto.
5. Classificar o risco inerente.
6. Identificar controles existentes.
7. Planejar medidas de tratamento.
8. Reavaliar o risco após os controles.
9. Monitorar e revisar os resultados.

As classificações iniciais são estimativas qualitativas.

Não representam probabilidades estatísticas medidas
em ambientes operacionais.

Na revisão 1.1.0, os IDs e pontuações inerentes R-01 a R-20 foram
preservados. As novas pontuações R-21 a R-29 são propostas qualitativas
para revisão pela manutenção, não riscos residuais aceitos. Consideram
cenários de interpretação ou ampliação indevida da finalidade experimental.
Os indicadores dos experimentos orientam a identificação dos riscos, mas
não são convertidos diretamente em valores de probabilidade ou impacto.

## 6. Escala de probabilidade

| Valor | Classificação | Descrição |
|---|---|---|
| 1 | Rara | Ocorrência pouco plausível no contexto |
| 2 | Improvável | Pode ocorrer em condições específicas |
| 3 | Possível | Existe possibilidade relevante |
| 4 | Provável | Condições favoráveis à ocorrência |
| 5 | Muito provável | Exposição frequente ou recorrente |

A probabilidade deve considerar o contexto de utilização,
a exposição do sistema e a qualidade das evidências.

## 7. Escala de impacto

| Valor | Classificação | Descrição |
|---|---|---|
| 1 | Insignificante | Efeito operacional mínimo |
| 2 | Baixo | Impacto limitado e reversível |
| 3 | Moderado | Prejuízo relevante à qualidade ou operação |
| 4 | Alto | Comprometimento significativo de segurança ou privacidade |
| 5 | Severo | Consequências graves para pessoas, dados ou ativos críticos |

Quando houver múltiplas dimensões de impacto,
deve-se considerar a consequência mais relevante.

## 8. Cálculo do risco

Risco = Probabilidade x Impacto

| Pontuação | Classificação |
|---|---|
| 1 a 4 | Baixo |
| 5 a 9 | Moderado |
| 10 a 16 | Alto |
| 17 a 25 | Crítico |

A multiplicação constitui um método simplificado
de priorização qualitativa adotado pelo projeto.

A pontuação não representa uma medida financeira
ou uma probabilidade matemática de incidente.

## 9. Matriz de classificação

| Probabilidade / Impacto | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| 5 - Muito provável | 5 | 10 | 15 | 20 | 25 |
| 4 - Provável | 4 | 8 | 12 | 16 | 20 |
| 3 - Possível | 3 | 6 | 9 | 12 | 15 |
| 2 - Improvável | 2 | 4 | 6 | 8 | 10 |
| 1 - Rara | 1 | 2 | 3 | 4 | 5 |

## 10. Critérios de tratamento

| Nível | Tratamento recomendado |
|---|---|
| Baixo | Monitorar e avaliar possibilidade de aceitação |
| Moderado | Planejar tratamento e acompanhar controles |
| Alto | Priorizar tratamento e revisão formal |
| Crítico | Evitar ou suspender a atividade afetada até avaliação adequada |

A aceitação de riscos não deve ocorrer automaticamente.

Deve considerar obrigações legais, contexto operacional,
impactos sobre terceiros e limitações do projeto.

## 11. Registro de riscos inerentes

As pontuações abaixo são propostas preliminares,
considerando cenários plausíveis antes da redução
atribuída aos controles existentes.

P = Probabilidade.

I = Impacto.

R = Pontuação de risco.

| ID | Dimensão | Evento de risco | P | I | R | Nível |
|---|---|---|---:|---:|---:|---|
| R-01 | Cibersegurança | Falsos positivos nas regras | 4 | 3 | 12 | Alto |
| R-02 | Cibersegurança | Falsos negativos nas regras | 4 | 5 | 20 | Crítico |
| R-03 | Cibersegurança | Vulnerabilidades em dependências | 3 | 4 | 12 | Alto |
| R-04 | Cibersegurança | Práticas inseguras no código | 3 | 4 | 12 | Alto |
| R-05 | Cibersegurança | Comprometimento da cadeia de suprimentos de software | 3 | 5 | 15 | Alto |
| R-06 | Inteligência Artificial | Interpretação do anomaly score como probabilidade de ataque | 4 | 5 | 20 | Crítico |
| R-07 | Inteligência Artificial | Viés decorrente da referência sintética | 4 | 4 | 16 | Alto |
| R-08 | Inteligência Artificial | Mudança nas distribuições dos dados | 3 | 4 | 12 | Alto |
| R-09 | Inteligência Artificial | Decisão automatizada sem supervisão humana | 3 | 5 | 15 | Alto |
| R-10 | Inteligência Artificial | Dependência dos alertas produzidos pelas regras | 4 | 4 | 16 | Alto |
| R-11 | Privacidade | Exposição de identificadores pessoais nos relatórios | 3 | 5 | 15 | Alto |
| R-12 | Privacidade | Tratamento de dados sem autorização ou finalidade adequada | 3 | 5 | 15 | Alto |
| R-13 | Privacidade | Retenção excessiva de informações | 3 | 4 | 12 | Alto |
| R-14 | Operacional | Processamento de dados inválidos ou incompletos | 4 | 3 | 12 | Alto |
| R-15 | Operacional | Indisponibilidade ou consumo excessivo de recursos | 3 | 4 | 12 | Alto |
| R-16 | Operacional | Perda da reprodutibilidade científica | 3 | 3 | 9 | Moderado |
| R-17 | Governança | Uso do projeto em produção sem validação | 3 | 5 | 15 | Alto |
| R-18 | Governança | Documentação desatualizada | 3 | 3 | 9 | Moderado |
| R-19 | Governança | Alterações de código sem revisão adequada | 3 | 4 | 12 | Alto |
| R-20 | Governança | Generalização indevida dos resultados científicos | 4 | 4 | 16 | Alto |
| R-21 | Inteligência Artificial / XAI | Interpretação dos contrastes como causalidade ou contribuições aditivas | 4 | 5 | 20 | Crítico |
| R-22 | Inteligência Artificial / XAI | Confusão entre suporte sintético e confiança, certeza ou plausibilidade operacional | 4 | 4 | 16 | Alto |
| R-23 | Inteligência Artificial | Colisão de características e baixa discriminação contextual ocultadas por explicações consistentes | 4 | 4 | 16 | Alto |
| R-24 | Governança / XAI | Mudança hipotética de classificação usada para alterar prioridade, descartar alerta ou acionar resposta | 4 | 5 | 20 | Crítico |
| R-25 | Privacidade / XAI | Vinculação de identificadores e metadados da explicação a registros pessoais ou sensíveis | 3 | 5 | 15 | Alto |
| R-26 | Operacional / XAI | Apresentação gráfica, arredondamento ou associação ao alerta incorreto induz interpretação equivocada | 3 | 4 | 12 | Alto |
| R-27 | Governança científica | Ajuste retrospectivo de modelo, referência ou critérios ao conjunto congelado | 3 | 4 | 12 | Alto |
| R-28 | Governança científica | Sobrescrita ou perda de baselines, manifestos e artefatos históricos | 3 | 4 | 12 | Alto |
| R-29 | Operacional / XAI | Explicação indisponível ou entrada inválida interpretada como ausência de risco | 3 | 3 | 9 | Moderado |

### 11.1. Evidências experimentais que motivam a revisão

| Achado | Evidência e interpretação | Riscos relacionados |
|---|---|---|
| Discriminação contextual limitada do Isolation Forest | 200 casos principais: accuracy 50%, FPR 76%, FNR 24%, ROC-AUC 0,5184. Não são taxas operacionais. | R-06, R-07, R-20, R-23 |
| Colisões de características | 184/200 casos principais em vetores com rótulos conflitantes; teto empírico retrospectivo de 54% neste conjunto. | R-07, R-23, R-27 |
| Consistência da XAI | 240/240 explicações, 720/720 contrastes válidos, 240/240 scores e classificações históricas correspondentes (tolerância absoluta de 1e-12 para scores). Não comprova eficácia de detecção. | R-20, R-21, R-23 |
| Limitação de suporte | 678/720 contrastes (94,17%) com coincidência exata; 42 sem suporte, todos CSAI-002. Também 28/240 vetores observados sem suporte, da mesma regra. | R-07, R-22, R-23 |
| Sensibilidade hipotética | 324/720 mudanças de classificação (45%); 150/720 deltas zero na tolerância. Não representam correções de alertas. | R-21, R-24 |
| Interface demonstrativa | Quatro scores e 12 contrastes coerentes na precisão exibida. Escala do gráfico CSAI-002 parcialmente recortada em uma captura, sem nova evidência visual específica. | R-26, R-29 |
| Repetibilidade e integridade | Duas execuções XAI registradas; igualdade dos relatórios dentro de cada execução e diferença de plataforma entre execuções, conforme documentação. | R-16, R-28 |

Os achados são oriundos das baselines de IA e XAI v1.0.0, da revisão
Model Card v1.2.0 e das capturas demonstrativas. A avaliação XAI reutiliza
o conjunto congelado de 200 casos principais e 40 desafios sem rótulo
conclusivo. Suas verificações são diagnósticas, não constituem validação
externa, medida de utilidade SOC ou estimativa de risco residual.

## 12. Controles existentes

| ID | Controle | Situação |
|---|---|---|
| C-01 | Testes automatizados com Pytest | Implementado |
| C-02 | Auditoria de dependências com Pip-audit | Implementado |
| C-03 | Análise estática com Bandit | Implementado |
| C-04 | Permissões de leitura nos workflows | Implementado |
| C-05 | Persistência de credenciais desabilitada nos checkouts | Implementado |
| C-06 | Identificadores determinísticos de alertas | Implementado |
| C-07 | Deduplicação conservadora de eventos | Implementado |
| C-08 | Trilha de processamento | Implementado |
| C-09 | Avaliação sintética automatizada | Implementado |
| C-10 | Preservação da baseline científica | Implementado |
| C-11 | Registro SHA-256 do dataset | Implementado |
| C-12 | Verificação automatizada de reprodutibilidade | Implementado |
| C-13 | Model Card do Isolation Forest | Documentado |
| C-14 | Avisos sobre limitações do modelo | Implementado |
| C-15 | Restrições de upload e processamento | Implementado |
| C-16 | Utilização de pull requests e controle de versão | Adotado |
| C-17 | Supervisão humana | Requisito documentado |
| C-18 | Política de IA responsável | Planejado na v1.0.0; situação atual a confirmar na revisão do documento |
| C-19 | Avaliação independente do modelo de IA | Planejado |
| C-20 | Monitoramento de model drift | Planejado |
| C-21 | Protocolo de contrastes independentes por bloco, referência fixa e limitações explícitas | Documentado (PR #34) |
| C-22 | Explicador com validação de domínio, suporte exato e retorno de indisponibilidade; testes específicos | Implementado (PR #35) |
| C-23 | Avaliador XAI, testes, workflow dedicado e baseline histórica versionada | Implementado e documentado (PRs #36 a #39) |
| C-24 | Avaliação contextual independente em novo conjunto e revisão de utilidade por analistas | Planejado; não realizado |
| C-25 | Painel XAI sob demanda com scores, suporte, avisos e contrastes separados dos alertas | Implementado (PR #40) |
| C-26 | Validação visual ampliada, estados indisponíveis e testes de compreensão e acessibilidade da interface | Parcial: quatro alertas conferidos; ampliação pendente |
| C-27 | Minimização de campos da saída XAI e verificação estrutural de campos proibidos | Implementado no escopo do explicador e avaliador; revisão integral de privacidade pendente |
| C-28 | Verificações de não regressão do score e classificação e identidade da instância do modelo | Implementado no avaliador; não substitui revisão humana |
| C-29 | Rejeição de saída existente ou protegida no avaliador XAI; registro de hashes e manifestos | Implementado; recuperação e retenção de longo prazo a verificar |

A existência de um controle não comprova isoladamente
sua eficácia em todos os cenários.

Controles documentados não devem ser confundidos com
mecanismos técnicos obrigatórios.

Os controles anteriores são mantidos conforme o registro histórico, sem
revalidação integral nesta revisão. A situação dos novos controles reflete
os documentos, código local disponível e registros de integração fornecidos.
O PR #41 (merge `5217e9f`) registrou sucesso dos workflows Bandit #68,
avaliação de regras #74 e testes #113; tais resultados não equivalem
a auditoria de riscos ou comprovação de eficácia operacional.

A verificação de campos da XAI é limitada à saída própria da explicação.
Os relatórios já existentes podem conter identificadores. A XAI sob demanda
não foi incorporada a esses relatórios nesta etapa. Downloads, restrição de
upload público e ocultação do painel foram relatados de forma geral pela
usuária; não houve teste independente desses fluxos nesta revisão.

## 13. Plano de tratamento

| Risco | Controles relacionados | Tratamento recomendado | Prioridade |
|---|---|---|---|
| R-01 | C-01, C-09 | Ampliar contexto e validar falsos positivos | Alta |
| R-02 | C-01, C-09 | Expandir cenários positivos independentes | Crítica |
| R-03 | C-02 | Monitorar e atualizar dependências | Alta |
| R-04 | C-01, C-03 | Revisar resultados SAST e corrigir problemas | Alta |
| R-05 | C-02, C-04, C-05 | Fixar versões e avaliar integridade da cadeia de suprimentos | Alta |
| R-06 | C-13, C-14, C-17 | Reforçar avisos e orientação ao usuário | Crítica |
| R-07 | C-13, C-14 | Desenvolver avaliação independente e representativa | Alta |
| R-08 | C-20 | Desenvolver mecanismos de monitoramento de distribuição | Alta |
| R-09 | C-13, C-17 | Estabelecer procedimentos de revisão humana | Alta |
| R-10 | C-09, C-13 | Avaliar cobertura e integração entre regras e IA | Alta |
| R-11 | C-13, C-15 | Revisar campos exportados e minimizar identificadores | Alta |
| R-12 | C-13, C-15 | Documentar finalidade e requisitos de autorização | Alta |
| R-13 | C-13 | Definir retenção e descarte conforme contexto | Alta |
| R-14 | C-01, C-07, C-08, C-15 | Ampliar testes de validação de entrada | Alta |
| R-15 | C-15 | Realizar testes de desempenho e limites de recursos | Alta |
| R-16 | C-10, C-11, C-12 | Registrar versões e verificar integridade da baseline | Moderada |
| R-17 | C-13, C-14 | Manter restrições de finalidade experimental | Alta |
| R-18 | C-16 | Revisar documentação a cada release | Moderada |
| R-19 | C-01, C-03, C-16 | Avaliar proteção da branch e checks obrigatórios | Alta |
| R-20 | C-09, C-10, C-13 | Comunicar limites metodológicos e evitar generalizações | Alta |
| R-21 | C-13, C-14, C-21, C-25 | Explicitar que os contrastes são independentes, não aditivos e não causais; vedar inferência de causa a partir do delta | Crítica |
| R-22 | C-21, C-22, C-25 | Exibir ausência de coincidência sem inventar confiança; avaliar vetores sem suporte em cenários separados | Alta |
| R-23 | C-13, C-19, C-23, C-24 | Investigar características contextuais autorizadas; comparar referências simples em novo conjunto independente | Alta |
| R-24 | C-17, C-21, C-22, C-25, C-28 | Manter alerta, severidade e decisão original; exigir revisão humana para decisões operacionais | Crítica |
| R-25 | C-11, C-15, C-22, C-27 | Minimizar campos, revisar associações e controlar acesso e retenção; não publicar evidências reais | Alta |
| R-26 | C-01, C-22, C-25, C-26 | Conferir tabela, escala, classificação bruta e vínculo com alerta em diferentes estados e navegadores | Alta |
| R-27 | C-10, C-13, C-21, C-23, C-24 | Separar desenvolvimento de avaliação inédita; versionar critérios e registrar resultados negativos | Alta |
| R-28 | C-10, C-11, C-12, C-23, C-29 | Preservar relatórios históricos e cópias dos artefatos; gerar novos arquivos e registrar hashes e ambiente | Alta |
| R-29 | C-01, C-22, C-25, C-26 | Comunicar indisponibilidade sem valores fictícios e preservar alerta original | Moderada |

As ações recomendadas deverão ser registradas
em issues ou no roadmap do projeto, quando aprovadas.

### 13.1. Critérios propostos de verificação dos novos tratamentos

| Risco | Evidência a obter ou complementar |
|---|---|
| R-21 | Avisos e exemplos revisados; avaliação de compreensão por usuários ainda pendente |
| R-22 | Testar apresentação com e sem suporte; não converter suporte em probabilidade |
| R-23 | Avaliação em conjunto novo, com auditoria de colisões e vazamento de rótulos; revisão independente pendente |
| R-24 | Testes de não mutação e revisão do fluxo de decisão; verificar ausência de ações automáticas |
| R-25 | Inventário de campos e revisão de privacidade dos fluxos de interface, logs e relatórios; não presumir anonimização |
| R-26 | Nova captura CSAI-002 com eixo completo; testes de troca de seleção, arredondamento e estados indisponíveis |
| R-27 | Protocolo e partição congelados antes da nova avaliação; revisão de alterações e rastreabilidade |
| R-28 | Verificação de integridade, rejeição de sobrescrita e recuperação de cópias; retenção externa a confirmar |
| R-29 | Testes de entradas inválidas, ausência de alertas e falhas de explicação; validação de interface pendente |

A manutenção do projeto é a responsável proposta por coordenar esses
tratamentos. As prioridades são preliminares; não representam prazos
aprovados, designação de equipe externa ou aceitação de risco.

## 14. Risco residual

O risco residual corresponde ao risco que permanece
após a aplicação e avaliação dos controles.

Sua determinação exige reavaliar a probabilidade
e o impacto considerando evidências de eficácia.

Nesta versão da matriz, os riscos residuais dos 29 registros permanecem
pendentes de avaliação. Nenhuma aceitação formal é registrada.

A conclusão de testes, a publicação de documentação e a consistência
experimental da XAI não autorizam, isoladamente, diminuir P ou I.
Para riscos críticos, manter a restrição de finalidade e evitar a
atividade afetada (por exemplo, decisão autônoma baseada no modelo ou
nos contrastes) até avaliação adequada, conforme a seção 10.

Não serão atribuídas reduções arbitrárias de pontuação
apenas pela existência de controles documentados.

Cada reavaliação deverá registrar:

- Identificador do risco.
- Controle aplicado.
- Evidência de implementação.
- Evidência de eficácia.
- Probabilidade residual.
- Impacto residual.
- Pontuação residual.
- Responsável pela avaliação.
- Decisão de tratamento ou aceitação.
- Data da próxima revisão.

## 15. Estratégias de resposta ao risco

### Evitar

Interromper ou não iniciar atividades cujo risco
não seja aceitável.

### Reduzir

Aplicar controles para diminuir a probabilidade
ou as consequências de um evento.

### Compartilhar

Distribuir responsabilidades mediante acordos
adequados, quando aplicável.

### Aceitar

Registrar formalmente uma decisão fundamentada
sobre determinado risco residual.

A aceitação não elimina a responsabilidade pela
revisão e pelo monitoramento.

## 16. Indicadores de monitoramento

| Indicador | Fonte |
|---|---|
| Testes aprovados e reprovados | GitHub Actions |
| Vulnerabilidades em dependências | Pip-audit |
| Ocorrências de segurança no código | Bandit |
| Falsos positivos e falsos negativos das regras | Relatório científico |
| Integridade da base experimental | SHA-256 |
| Reprodutibilidade dos relatórios | Workflow de avaliação |
| Eventos inválidos e duplicados | Trilha de processamento |
| Riscos sem tratamento definido | Registro de riscos |
| Atualizações do modelo | Model Card |
| Riscos residuais avaliados | Revisões da matriz |
| Discriminação contextual e colisões de características | Baseline da IA e avaliações futuras em conjunto independente |
| Cobertura, fidelidade e falhas da XAI | Relatório de avaliação XAI |
| Suporte exato e ausência de suporte por regra e bloco | Relatório de avaliação XAI |
| Mudanças hipotéticas de classe e deltas zero | Relatório de avaliação XAI; diagnóstico, sem meta operacional |
| Estados indisponíveis, escala e vínculo alerta-explicação | Testes e evidências de interface |
| Integridade e recuperação de artefatos históricos | Manifestos SHA-256 e verificações de recuperação |
| Compreensão, utilidade e privacidade da XAI | Avaliações específicas a planejar |

Indicadores experimentais não devem ser interpretados
como métricas de produção.

## 17. Responsabilidades propostas

### Manutenção do projeto

- Coordenar a gestão de riscos.
- Priorizar medidas de tratamento.
- Revisar alterações.
- Atualizar a documentação.
- Registrar decisões de aceitação.
- Preservar baselines e evidências; revisar limites de interpretação da XAI.

### Colaboradores

- Identificar e comunicar riscos.
- Propor melhorias.
- Documentar alterações.
- Respeitar os controles de segurança.

### Usuários

- Respeitar a finalidade experimental.
- Utilizar dados sintéticos ou devidamente autorizados.
- Interpretar resultados com cautela.
- Manter supervisão humana.
- Não interpretar contrastes como causas, probabilidades ou recomendações de resposta.

Essas responsabilidades representam uma proposta
de governança proporcional ao projeto.

Não implicam a existência de equipes formais
ou responsáveis externos já designados.

## 18. Comunicação de vulnerabilidades

Possíveis vulnerabilidades de segurança deverão
ser comunicadas conforme a política do projeto.

Referência:

[Security Policy](../SECURITY.md)

Não devem ser publicados dados pessoais, credenciais,
logs confidenciais ou evidências sensíveis em issues
públicas.

## 19. Revisão e monitoramento

A matriz deverá ser revisada:

- Antes de cada release relevante.
- Quando houver alterações significativas no código.
- Quando novas fontes de dados forem introduzidas.
- Quando ocorrer alteração do modelo de IA.
- Quando forem identificadas vulnerabilidades.
- Quando surgirem novos riscos de privacidade.
- Quando houver mudança da finalidade do sistema.
- Após novas avaliações científicas.
- Quando houver mudança na referência, no método XAI ou na interface de explicação.
- Quando surgirem evidências de interpretação incorreta, falhas de suporte ou exposição de dados.
- Após alterações na política de IA responsável.

Recomenda-se revisão periódica trimestral,
mesmo na ausência de alterações significativas.

## 20. Documentos relacionados

- [Scientific Evaluation](EVALUATION.md)
- [Model Card](MODEL_CARD.md)
- [Roadmap](ROADMAP.md)
- [Master Plan](../MASTER_PLAN.md)
- [Security Policy](../SECURITY.md)
- [Contributing Guidelines](../CONTRIBUTING.md)
- [Scientific Baseline](../reports/evaluation_baseline_v1.0.0.json)
- [Protocolo de avaliação da IA](ANOMALY_EVALUATION_PROTOCOL.md)
- [Resultados da avaliação da IA](ANOMALY_EVALUATION_RESULTS.md)
- [Baseline da IA](../reports/anomaly_evaluation_v1.0.0.json)
- [Protocolo XAI](XAI_PROTOCOL.md)
- [Resultados da avaliação XAI](XAI_EVALUATION_RESULTS.md)
- [Baseline XAI](../reports/xai_evaluation_v1.0.0.json)
- [Política de IA responsável](RESPONSIBLE_AI_POLICY.md) — revisão de alinhamento pendente.

## 21. Referências externas

- ISO 31000:2018:
  https://www.iso.org/standard/31000

- ISO/IEC 27005:2022:
  https://www.iso.org/standard/80585.html

## 22. Conclusão

A gestão de riscos integra o processo de desenvolvimento
responsável do CyberShield AI.

A identificação transparente de riscos e limitações
contribui para a segurança, a governança, a privacidade
e a melhoria contínua do projeto.

Esta matriz estabelece uma avaliação preliminar,
sujeita a revisão e validação.

A revisão 1.1.0 amplia o registro de 20 para 29 riscos, mantendo as
pontuações históricas e acrescentando controles e tratamentos associados
à XAI. Os riscos residuais permanecem sem avaliação e sem aceitação formal.
A coerência experimental não sustenta ampliação da finalidade.

O CyberShield AI permanece um projeto experimental,
educacional, defensivo e colaborativo.

### Histórico da matriz

| Versão | Data | Alteração |
|---|---|---|
| 1.0.0 | 10/12/2026 | Registro inicial de 20 riscos e 20 controles para v3.4.0 |
| 1.1.0 | 15/12/2026 | Inclusão de nove riscos e nove controles associados à IA, XAI e governança científica, com critérios de tratamento e monitoramento |

Esta revisão documental não altera o modelo, as regras, os relatórios
históricos, os parâmetros ou a versão oficial do software.

---

CyberShield AI Community

Open Source Cybersecurity, Responsible AI,
Risk Management and Scientific Reproducibility.

Developed by Janice Lira dos Santos.

MIT License.
