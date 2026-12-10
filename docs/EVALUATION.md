
# CyberShield AI — Scientific Detection Evaluation

## 1. Identificação

| Informação | Descrição |
|---|---|
| Projeto | CyberShield AI Community |
| Autora | Janice Lira dos Santos |
| Licença | MIT |
| Data da avaliação | 10/12/2026 |
| Motor de detecção | v3.3.0 |
| Dataset | Synthetic Detection Evaluation |
| Versão do dataset | 1.0.0 |
| Versão do relatório | 1.0 |
| Natureza dos dados | Exclusivamente sintéticos |
| Ambiente experimental | Python 3.12 / GitHub Actions |
| Commit da avaliação original | cdf83183e3f9b6a760c7a804b74ba1433b7f2e4a |
| Baseline | evaluation_baseline_v1.0.0.json |

## 2. Objetivo

Esta avaliação tem como objetivo estabelecer uma linha de base
experimental reproduzível para as regras de detecção do
CyberShield AI.

Busca-se identificar:

- Verdadeiros positivos.
- Verdadeiros negativos.
- Falsos positivos.
- Falsos negativos.
- Limitações das heurísticas.
- Oportunidades de melhoria.
- Indicadores quantitativos para comparação entre versões.

O experimento possui finalidade educacional e científica
exploratória. Não constitui certificação de segurança nem
validação para ambientes de produção.

## 3. Escopo da avaliação

A avaliação contempla exclusivamente o motor de regras.

| Regra | Descrição |
|---|---|
| CSAI-001 | Possível força bruta |
| CSAI-002 | Possível pulverização de senhas |
| CSAI-003 | Alteração suspeita de parâmetro OT |
| CSAI-004 | Evento de malware informado |

O modelo experimental Isolation Forest não integra
esta avaliação.

## 4. Base experimental

O conjunto de dados está disponível em:

[data/evaluation_scenarios.json](../data/evaluation_scenarios.json)

Características:

- 16 cenários sintéticos.
- 36 eventos normalizados.
- Nenhum evento duplicado descartado.
- Quatro regras avaliadas.
- Quatro cenários por regra.
- Oito cenários positivos de referência.
- Oito cenários negativos de referência.

Os rótulos foram definidos antes da execução da avaliação,
considerando a atividade simulada subjacente.

A base inclui situações legítimas, atividades maliciosas
simuladas, telemetria incompleta e informações incorretas.

Sua composição foi intencionalmente desafiadora e não
representa a frequência natural de incidentes em produção.

## 5. Metodologia

Cada cenário é processado independentemente pelo motor
de detecção.

A unidade de avaliação é o par cenário-regra-alvo
(scenario_target_rule).

O procedimento compreende:

1. Leitura do conjunto de dados.
2. Validação da estrutura experimental.
3. Normalização dos eventos.
4. Deduplicação conservadora.
5. Execução das regras de detecção.
6. Identificação de alertas da regra-alvo.
7. Comparação com o rótulo de referência.
8. Classificação em TP, TN, FP ou FN.
9. Cálculo das métricas individuais e consolidadas.
10. Exportação dos resultados em JSON.

A previsão é considerada positiva quando pelo menos um
alerta da regra-alvo é produzido.

Alertas de outras regras não são contabilizados na
classificação daquele cenário.

## 6. Parâmetros experimentais

| Parâmetro | Valor |
|---|---:|
| Janela temporal | 10 minutos |
| Limiar de falhas de autenticação | 5 |
| Limiar de contas distintas | 4 |

Os parâmetros permanecem fixos durante a avaliação.

## 7. Matriz de confusão

| Referência | Detectado | Não detectado |
|---|---:|---:|
| Positivo | TP = 4 | FN = 4 |
| Negativo | FP = 4 | TN = 4 |

Definições:

- TP: atividade positiva corretamente detectada.
- TN: atividade negativa corretamente não sinalizada.
- FP: atividade negativa incorretamente sinalizada.
- FN: atividade positiva não detectada.

## 8. Métricas de avaliação

| Métrica | Fórmula | Resultado |
|---|---|---:|
| Accuracy | (TP + TN) / Total | 50% |
| Precision | TP / (TP + FP) | 50% |
| Recall | TP / (TP + FN) | 50% |
| F1-Score | 2TP / (2TP + FP + FN) | 50% |
| FPR | FP / (FP + TN) | 50% |
| FNR | FN / (FN + TP) | 50% |

Quando o denominador de uma métrica é igual a zero,
o sistema retorna null no relatório JSON, indicando
que o indicador é matematicamente indefinido.

## 9. Resultados por regra

| Regra | TP | TN | FP | FN | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| CSAI-001 | 1 | 1 | 1 | 1 | 50% | 50% | 50% |
| CSAI-002 | 1 | 1 | 1 | 1 | 50% | 50% | 50% |
| CSAI-003 | 1 | 1 | 1 | 1 | 50% | 50% | 50% |
| CSAI-004 | 1 | 1 | 1 | 1 | 50% | 50% | 50% |
| Total | 4 | 4 | 4 | 4 | 50% | 50% | 50% |

Cada regra apresentou dois resultados corretos e
dois incorretos.

## 10. Resultados individuais

| Cenário | Regra | Referência | Detecção | Resultado |
|---|---|---|---|---|
| BF-001 | CSAI-001 | Positiva | Sim | TP |
| BF-002 | CSAI-001 | Negativa | Não | TN |
| BF-003 | CSAI-001 | Negativa | Sim | FP |
| BF-004 | CSAI-001 | Positiva | Não | FN |
| PS-001 | CSAI-002 | Positiva | Sim | TP |
| PS-002 | CSAI-002 | Negativa | Não | TN |
| PS-003 | CSAI-002 | Negativa | Sim | FP |
| PS-004 | CSAI-002 | Positiva | Não | FN |
| OT-001 | CSAI-003 | Positiva | Sim | TP |
| OT-002 | CSAI-003 | Negativa | Não | TN |
| OT-003 | CSAI-003 | Negativa | Sim | FP |
| OT-004 | CSAI-003 | Positiva | Não | FN |
| MW-001 | CSAI-004 | Positiva | Sim | TP |
| MW-002 | CSAI-004 | Negativa | Não | TN |
| MW-003 | CSAI-004 | Negativa | Sim | FP |
| MW-004 | CSAI-004 | Positiva | Não | FN |

## 11. Análise crítica

### CSAI-001 — Força bruta

Falhas legítimas repetidas podem apresentar padrões
semelhantes aos de atividades maliciosas.

A telemetria limitada pode impedir a identificação
de uma atividade positiva simulada.

### CSAI-002 — Pulverização de senhas

Usuários legítimos que compartilham uma origem de rede
podem produzir padrões semelhantes aos de um ataque.

A correlação com informações de identidade e contexto
operacional constitui uma oportunidade de melhoria.

### CSAI-003 — Segurança OT

A regra depende das informações de autorização
presentes nos eventos.

Metadados incorretos ou ausentes podem provocar
classificações inadequadas.

A validação deve envolver especialistas responsáveis
pelo ambiente operacional.

### CSAI-004 — Malware

A regra processa notificações de malware recebidas
na telemetria.

Ela não realiza análise direta de arquivos,
engenharia reversa ou detecção independente de malware.

A ausência ou incorreção das notificações limita
a capacidade de classificação.

## 12. Reprodutibilidade

A avaliação é implementada nos seguintes módulos:

- src/engine.py
- src/evaluation.py
- src/evaluation_report.py

Para reproduzir a avaliação histórica, utilize o commit:

    git checkout cdf83183e3f9b6a760c7a804b74ba1433b7f2e4a

Na raiz do repositório, execute:

    python -m src.evaluation_report

O relatório será gerado em:

    reports/evaluation_results.json

Para gerar um segundo relatório:

    python -m src.evaluation_report --output reports/evaluation_repeat.json

Em ambiente Linux, os arquivos podem ser comparados com:

    cmp reports/evaluation_results.json reports/evaluation_repeat.json

A automação do GitHub Actions realiza essa comparação
para verificar a igualdade dos resultados gerados
em duas execuções no mesmo ambiente.

A reprodução entre diferentes ambientes e versões
do motor deve ser verificada separadamente.

## 13. Integridade da base experimental

O relatório registra o SHA-256 dos bytes do dataset.

Hash registrado na avaliação original:

    21a649fece5acdd931d4170c758d957140d4fb8d8e0d6a07a83d0fe787597c37

Para verificar o hash em ambiente Linux:

    sha256sum data/evaluation_scenarios.json

A comparação com o hash registrado permite verificar
se os bytes do conjunto de dados correspondem
aos utilizados no experimento original.

O hash não constitui assinatura digital nem comprova
a validade científica dos rótulos.

## 14. Automação

Workflow:

[.github/workflows/evaluation.yml](../.github/workflows/evaluation.yml)

A automação contempla:

- Execução em Python 3.12.
- Geração automatizada do relatório.
- Comparação de resultados reproduzidos.
- Permissões de leitura do repositório.
- Publicação de artefatos.
- Retenção de artefatos por 30 dias.
- Ausência de commits automáticos.

A aprovação do workflow demonstra que o procedimento
automatizado foi executado com sucesso.

Não significa que o motor detecta todas as ameaças.

## 15. Preservação da baseline

O relatório original está disponível em:

[Evaluation Baseline v1.0.0](../reports/evaluation_baseline_v1.0.0.json)

A baseline deve permanecer preservada para comparações
históricas.

Novos experimentos devem utilizar relatórios
identificados separadamente.

Alterações na base experimental devem ser documentadas,
versionadas e acompanhadas de novos identificadores
de integridade.

## 16. Limitações científicas

- Amostra reduzida de 16 cenários.
- Dados exclusivamente sintéticos.
- Distribuição artificialmente equilibrada.
- Ausência de validação externa independente.
- Avaliação restrita às quatro regras existentes.
- Avaliação limitada à regra-alvo de cada cenário.
- Ausência de avaliação do Isolation Forest.
- Dependência da qualidade da telemetria.
- Ausência de validação em ambientes de produção.
- Ausência de avaliação representativa de escala.

Os resultados não devem ser interpretados como
estimativas gerais de desempenho em ambientes reais.

## 17. Melhorias futuras

O desenvolvimento futuro poderá contemplar:

- Enriquecimento contextual de eventos.
- Correlação entre múltiplas fontes de telemetria.
- Validação das informações de identidade.
- Tratamento explícito de metadados ausentes.
- Análise de falsos positivos e negativos.
- Ampliação dos cenários experimentais.
- Avaliação de casos limítrofes.
- Conjuntos independentes de validação.
- Revisão por especialistas e colaboradores.
- Avaliação separada do modelo experimental de IA.

Os parâmetros não devem ser ajustados exclusivamente
para maximizar os resultados da baseline histórica.

Novas abordagens deverão ser verificadas também
em conjuntos de dados independentes.

## 18. Ética, segurança e governança

O CyberShield AI adota uma abordagem defensiva,
educacional e colaborativa.

Princípios:

- Transparência dos resultados.
- Rastreabilidade das decisões.
- Privacidade e minimização de dados.
- Revisão humana obrigatória.
- Reconhecimento das limitações.
- Ausência de ações automatizadas de bloqueio.
- Utilização de dados sintéticos ou autorizados.
- Melhoria contínua e desenvolvimento responsável.

## 19. Conclusão

A avaliação experimental v1.0.0 apresentou acurácia,
precisão, recall e F1-Score de 50% nos cenários
sintéticos selecionados.

Esses resultados constituem uma linha de base
para orientar melhorias futuras, e não uma
certificação de eficácia operacional.

A preservação dos resultados, incluindo erros e
limitações, contribui para a transparência,
a reprodutibilidade e o desenvolvimento científico
do projeto.

---

CyberShield AI Community

Open Source Cybersecurity, Responsible AI,
Security Governance and Scientific Reproducibility.

Developed by Janice Lira dos Santos.

MIT License.
