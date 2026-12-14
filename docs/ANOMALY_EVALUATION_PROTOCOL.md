# CyberShield AI — Protocolo de avaliação experimental do Isolation Forest

**Versão do protocolo:** 1.0.0 (proposta, anterior à coleta de resultados)  
**Etapa:** 11.2 — Explainable AI & SOC Analytics (v3.5.0)  
**Data:** 14/12/2026  
**Status:** planejamento; nenhum resultado de desempenho obtido nesta etapa.

## 1. Objetivo e escopo

Avaliar o comportamento do modelo experimental de pontuação de anomalias em
alertas já produzidos pelo motor de regras. A unidade de avaliação é um alerta,
não um evento bruto, ataque ou incidente. O estudo não mede ameaças que não
produziram alertas, nem a eficácia operacional do motor de regras.

A avaliação inicial será realizada com dados sintéticos separados dos vetores
de treinamento. Independência entre conjuntos não implica validação externa,
representatividade operacional ou independência dos autores do projeto.

Questões de pesquisa:

- O modelo distingue alertas sintéticos típicos de alertas sintéticos atípicos,
  conforme critérios definidos antes da pontuação?
- Como o comportamento varia por categoria de alerta e por tipo de anomalia?
- As pontuações e decisões são reproduzíveis sob as mesmas condições?
- Quais limitações, erros e fatores de confusão devem orientar a evolução do modelo?

## 2. Modelo de referência congelado

Referência: `src/anomaly.py` da v3.4.0, conforme implementação revisada.
Antes de executar o experimento, registrar o commit efetivamente utilizado e
conferir a correspondência do arquivo com a referência. Preservar o código
original e a baseline histórica do motor de regras.

| Item | Configuração observada no código |
|---|---|
| Algoritmo | Isolation Forest |
| Vetores sintéticos de treinamento | 500 |
| Gerador de treinamento | NumPy default_rng(42) |
| Quantidade de evidências | Poisson(2), limitada a 0–100 |
| Severidade alta | Bernoulli com p = 0,15 |
| Categorias | Autenticação 0,75; OT 0,15; malware 0,10 |
| Árvores | 100 |
| Contamination | 0,1 |
| Random state do modelo | 42 |
| Pontuação | decision_function |
| Decisão de anomalia | predict == -1 |
| Precisão de exibição do score | Cinco casas decimais |

As cinco características, na ordem atual, são `evidence_count`,
`severity_high`, `rule_auth`, `rule_ot` e `rule_malware`.
As regras CSAI-001 e CSAI-002 compartilham a categoria de autenticação.
O modelo não utiliza diretamente identidade, endereço IP, horário, contexto
operacional ou conteúdo das evidências. Alertas com vetores idênticos não
podem ser distinguidos por essas características no modelo de referência.

O parâmetro contamination não representa prevalência real de ataques.
Pontuação negativa e classificação -1 indicam anomalia em relação ao modelo,
não confirmação de incidente. A classificação deve usar `predict`, não o
score arredondado, especialmente perto de zero.

## 3. Construção do conjunto de avaliação

### 3.1. Desenho inicial proposto

Criar um conjunto sintético rotulado com 200 alertas para a avaliação principal,
separado dos 500 vetores de treinamento. A distribuição equilibrada abaixo é
uma escolha experimental de viabilidade, não uma estimativa de prevalência.

| Regra | Típicos | Atípicos | Total |
|---|---:|---:|---:|
| CSAI-001 | 20 | 20 | 40 |
| CSAI-002 | 20 | 20 | 40 |
| CSAI-003 | 30 | 30 | 60 |
| CSAI-004 | 30 | 30 | 60 |
| Total | 100 | 100 | 200 |

Definir os rótulos com base em cenários sintéticos descritos antes da execução:
`0` = típico e `1` = atípico em relação à referência experimental do cenário.
Esses rótulos não representam benignidade, malícia ou risco operacional.

Os cenários típicos devem incluir variação plausível de quantidade de evidências,
severidade e categoria. Os atípicos devem explorar combinações incomuns,
sem depender exclusivamente de uma característica ou de valores extremos.
Documentar os critérios por família, a justificativa de cada rótulo e a
plausibilidade de cada combinação no contexto da regra. Combinações artificiais
que não possam surgir do motor devem ser identificadas e avaliadas separadamente,
como testes do modelo em nível de vetor, e não como alertas realistas do motor.

A distribuição de treinamento é conhecida pelos autores. Portanto, o estudo
pode favorecer cenários próximos das hipóteses usadas no desenvolvimento.
Não definir rótulos a partir de `predict`, `decision_function` ou resultados
observados do modelo. Não tratar a raridade de uma categoria isoladamente
como evidência de ataque. Uma revisão por terceiro, se disponível, deve ocorrer
antes da execução e ser registrada; não é presumida neste protocolo.

### 3.2. Casos desafiadores e testes de contrato

Planejar adicionalmente 40 casos de desafio (fora das métricas principais):
combinações ambíguas, categorias raras, severidade alta em contextos típicos,
telemetria insuficiente e alertas com vetores iguais mas contextos distintos.
Registrar limitações e divergências, sem forçar rótulos incertos. Casos de
entrada inválida, valores negativos, limite 100, regras desconhecidas e lista
vazia devem ser tratados em testes de engenharia separados, com comportamento
esperado explícito, não como prova de qualidade da detecção.

### 3.3. Separação e congelamento

- Usar semente de geração proposta `35001`, diferente da semente 42.
- Não copiar os registros de treinamento nem a demonstração como conjunto de teste.
- Registrar a procedência, a geração e a justificativa dos rótulos.
- Auditar duplicidades e coincidências de vetores dentro do conjunto e em
  relação ao treinamento, quando possível. Coincidências naturais de vetores
  discretos não significam necessariamente vazamento; documentar sua frequência.
- Reportar também desempenho por família de cenário e, se viável, uma análise
  de sensibilidade por vetores únicos, sem substituir o resultado principal.
- Congelar e versionar o conjunto e seu SHA-256 antes de executar o modelo.
- Não ajustar parâmetros, selecionar modelos ou alterar rótulos com base nesse
  conjunto e depois apresentar os mesmos resultados como avaliação independente.
- Se forem feitos ajustes, usar um conjunto de desenvolvimento separado e criar
  um novo conjunto de teste congelado para avaliação final, mantendo o histórico.

## 4. Estrutura proposta dos dados e artefatos

Caminhos sugeridos (ainda não implementados):

| Arquivo | Finalidade |
|---|---|
| `docs/ANOMALY_EVALUATION_PROTOCOL.md` | Este protocolo |
| `data/anomaly_evaluation_v1.0.0.json` | Alertas sintéticos, rótulos e metadados |
| `src/anomaly_evaluation.py` | Avaliador separado do motor de regras |
| `tests/test_anomaly_evaluation.py` | Testes do avaliador |
| `reports/anomaly_evaluation_v1.0.0.json` | Relatório versionado da avaliação |

Cada caso deve conter identificador único, família de cenário, regra, severidade,
quantidade de evidências, classificação esperada (ou indicação de ambiguidade
nos casos de desafio), justificativa e grupo de avaliação. Utilizar exclusivamente
identificadores fictícios; não incluir credenciais ou informações pessoais reais.

O avaliador deve construir os vetores por `alert_features` e pontuar com o
modelo de referência, sem repassar rótulos como características. A pontuação
bruta e a classificação podem ser obtidas em um módulo de avaliação separado,
sem alterar o contrato público de `score_alerts` nesta etapa.

## 5. Métricas e interpretação

Considerar a classe positiva como anomalia sintética (não ataque).

| Indicador | Definição |
|---|---|
| TP | Caso atípico rotulado e sinalizado pelo modelo |
| TN | Caso típico rotulado e não sinalizado |
| FP | Caso típico rotulado e sinalizado |
| FN | Caso atípico rotulado e não sinalizado |
| Precision | TP / (TP + FP) |
| Recall | TP / (TP + FN) |
| F1-Score | 2 × TP / (2 × TP + FP + FN) |
| FPR | FP / (FP + TN) |
| FNR | FN / (FN + TP) |
| Accuracy | (TP + TN) / total |

Registrar numeradores, denominadores e contagens por regra e família de cenário.
Quando um denominador for zero, registrar a métrica como indefinida (`null`),
não como zero artificial. Reportar a distribuição de scores e a proporção de
alertas sinalizados. AUC ROC e average precision podem ser análises adicionais
se as duas classes estiverem presentes, usando `-decision_function` como score
orientado à classe atípica, sem arredondamento prévio.

As metas preliminares do roadmap (Precision e Recall >= 90%, F1 >= 0,90 e
FPR <= 5%) são objetivos de pesquisa, não condições para ocultar resultados
ou evidência de eficácia operacional. O relatório deve distinguir métricas do
motor de regras e métricas do modelo de anomalias. Precision e outras métricas
podem variar com a composição do conjunto; não extrapolar a distribuição
artificialmente equilibrada para ambientes reais.

## 6. Reprodutibilidade e estabilidade

Registrar:

- Versão do protocolo, dataset, modelo de referência e commit.
- SHA-256 dos bytes do dataset congelado.
- Versões efetivas de Python, NumPy, scikit-learn e dependências relevantes.
- Sementes, parâmetros e ambiente de execução.
- Métricas globais, resultados por caso e limitações.

Reexecutar o experimento em processos separados no mesmo ambiente e comparar
identificadores, classificações, métricas e pontuações brutas (tolerância absoluta
proposta de 1e-10 para scores; igualdade exata para decisões e contagens).
Registrar divergências. Não prometer identidade entre ambientes ou versões
diferentes de dependências. Investigar estabilidade em sementes ou amostras
alternativas como experimento separado, sem alterar o resultado congelado.

## 7. Critérios de aceitação da etapa 11.2

- [ ] Protocolo revisado, versionado e aprovado antes da pontuação.
- [ ] Dataset congelado, com rótulos justificados e separação documentada.
- [ ] Modelo de referência e ambiente identificados.
- [ ] Avaliador implementado e testado, incluindo métricas indefinidas.
- [ ] Relatório com métricas, contagens, scores e resultados por caso.
- [ ] Análise de duplicidades, limitações e possíveis fatores de confusão.
- [ ] Reexecução documentada e divergências investigadas.
- [ ] Resultados desfavoráveis preservados, independentemente das metas.
- [ ] Model Card atualizado com os resultados e limites do estudo.
- [ ] Testes Python 3.11/3.12, Bandit e avaliação existente aprovados antes do merge.

A conclusão metodológica da etapa não exige atingir todas as metas de desempenho.
Resultados insatisfatórios deverão orientar hipóteses e melhorias subsequentes.
Não publicar afirmações de prontidão operacional ou de validação externa.

## 8. Segurança e governança

Manter o caráter defensivo, experimental e educacional. Não habilitar uploads
públicos, transmitir dados confidenciais ou executar ações de resposta autônomas.
Preservar a revisão humana e distinguir score, severidade, risco e incidente.
A avaliação de riscos residuais permanece uma entrega futura da v3.5.0.

## 9. Sequência de implementação

1. Integrar este protocolo por pull request exclusivamente documental.
2. Definir o catálogo de cenários e congelar o dataset de avaliação.
3. Implementar o avaliador e seus testes em branch própria.
4. Executar e arquivar a avaliação inicial, sem ajustes no modelo de referência.
5. Revisar erros, estabilidade e limitações; atualizar o Model Card.
6. Planejar explicabilidade e eventuais melhorias com base nas evidências.

**Nota:** este protocolo é uma proposta técnica. Nenhum dataset foi gerado,
nenhum modelo foi reexecutado e nenhuma métrica de desempenho foi verificada
para esta nova avaliação nesta etapa. A versão oficial permanece v3.4.0.
