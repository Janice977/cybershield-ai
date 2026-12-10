
# CyberShield AI — Risk Management Matrix

## 1. Identificação

| Informação | Descrição |
|---|---|
| Projeto | CyberShield AI Community |
| Autora | Janice Lira dos Santos |
| Documento | Matriz de Gestão de Riscos |
| Versão | 1.0.0 |
| Data | 10/12/2026 |
| Release de destino | v3.4.0 |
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
| C-18 | Política de IA responsável | Planejado |
| C-19 | Avaliação independente do modelo de IA | Planejado |
| C-20 | Monitoramento de model drift | Planejado |

A existência de um controle não comprova isoladamente
sua eficácia em todos os cenários.

Controles documentados não devem ser confundidos com
mecanismos técnicos obrigatórios.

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

As ações recomendadas deverão ser registradas
em issues ou no roadmap do projeto, quando aprovadas.

## 14. Risco residual

O risco residual corresponde ao risco que permanece
após a aplicação e avaliação dos controles.

Sua determinação exige reavaliar a probabilidade
e o impacto considerando evidências de eficácia.

Nesta versão da matriz, os riscos residuais permanecem
pendentes de avaliação.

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

Indicadores experimentais não devem ser interpretados
como métricas de produção.

## 17. Responsabilidades propostas

### Manutenção do projeto

- Coordenar a gestão de riscos.
- Priorizar medidas de tratamento.
- Revisar alterações.
- Atualizar a documentação.
- Registrar decisões de aceitação.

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

O CyberShield AI permanece um projeto experimental,
educacional, defensivo e colaborativo.

---

CyberShield AI Community

Open Source Cybersecurity, Responsible AI,
Risk Management and Scientific Reproducibility.

Developed by Janice Lira dos Santos.

MIT License.
