# CyberShield AI — Resultados da avaliação experimental do Isolation Forest

**Baseline:** v1.0.0  
**Protocolo:** v1.0.0  
**Data do experimento:** 14/12/2026  
**Etapa:** 11.2 — Explainable AI & SOC Analytics (v3.5.0)  
**Versão do motor registrada no relatório:** v3.4.0  
**Status:** experimento sintético concluído; desempenho contextual insuficiente; sem validação operacional.

## 1. Resumo executivo

A primeira avaliação experimental específica do Isolation Forest foi executada
com 240 casos sintéticos: 200 rotulados para avaliação principal e 40 de desafio
sem rótulo conclusivo. A acurácia contextual foi de 50%, a precisão de 50%, o
recall de 76%, o F1 de 0,603175 e a taxa de falsos positivos de 76%.

Os relatórios de dois processos separados no mesmo ambiente são idênticos byte
a byte. Esse resultado confirma a repetibilidade observada, não a eficácia
operacional. A principal limitação é a representação de entrada: 184 dos 200
casos principais compartilham vetores com rótulos conflitantes. O limite
empírico de acurácia de qualquer classificador determinístico restrito às cinco
características atuais, neste conjunto, é 54% (108/200).

Os resultados desfavoráveis são preservados como referência histórica. Não se
justifica afirmar que o modelo detecta ataques, confirma incidentes ou está
pronto para uso autônomo em SOC.

## 2. Objetivo, escopo e metodologia

O estudo mede a distinção entre alertas sintéticos típicos e atípicos segundo
contextos predefinidos, após a geração de alertas pelo motor de regras. Não mede
raridade estatística como verdade de referência, eficácia de detecção do motor,
prevalência de ataques ou desempenho sobre tráfego real. Os rótulos `0` e `1`
representam, respectivamente, típico e atípico; `null` identifica casos de desafio.

O [protocolo](ANOMALY_EVALUATION_PROTOCOL.md) foi integrado no PR #27, o
[dataset](../data/anomaly_evaluation_v1.0.0.json) no PR #28, o
[avaliador](../src/anomaly_evaluation.py) e seus
[testes](../tests/test_anomaly_evaluation.py) no PR #29 e o
[workflow](../.github/workflows/anomaly-evaluation.yml) no PR #30, antes da
execução de referência. O [relatório original](../reports/anomaly_evaluation_v1.0.0.json)
foi incorporado no PR #31 sem alteração pretendida de seu conteúdo científico.

### 2.1. Conjunto sintético

| Regra | Típicos | Atípicos | Desafios | Total |
|---|---:|---:|---:|---:|
| CSAI-001 | 20 | 20 | 10 | 50 |
| CSAI-002 | 20 | 20 | 10 | 50 |
| CSAI-003 | 30 | 30 | 10 | 70 |
| CSAI-004 | 30 | 30 | 10 | 70 |
| **Total** | **100** | **100** | **40** | **240** |

A semente 35001 organiza deterministicamente a ordem dos cenários predefinidos;
não é semente de treinamento. Conforme o dataset, os rótulos foram definidos
antes da pontuação, com justificativas contextuais, e não derivados das previsões.
Não há evidência de revisão independente dos rótulos por terceiro. O conjunto
balanceado foi desenhado para testar discriminação contextual, não para estimar
frequências do mundo real. Casos repetidos em espaço de características são
intencionais e não equivalem a observações estatisticamente independentes.

### 2.2. Modelo e avaliação

| Item | Configuração registrada |
|---|---|
| Algoritmo | Isolation Forest |
| Treinamento de referência | 500 vetores sintéticos benign-like |
| Semente de treinamento / random state | 42 / 42 |
| Árvores | 100 |
| Contamination | 0,1 |
| Características | `evidence_count`, `severity_high`, `rule_auth`, `rule_ot`, `rule_malware` |
| Motor de regras | janela de 10 min; limiar de falhas 5; contas distintas 4 |
| Unidade | um alerta-alvo por cenário |
| Pontuação | `decision_function`, sem arredondamento para avaliação |
| Decisão | `predict == -1` |

O avaliador valida o SHA-256 do dataset e reconstrói os alertas-alvo a partir das
receitas sintéticas; verifica características básicas do alerta e eventuais regras
adicionais. As 240 linhas de resultados por caso foram produzidas pela execução
bem-sucedida. Os vetores são extraídos por `alert_features`; `demo_model()` é
utilizado sem refit com os dados de avaliação. Contexto, rótulos e família de
cenário não são fornecidos ao modelo como características. O score orientado à
classe atípica para ROC-AUC e Average Precision é `-decision_function`.

`contamination=0.1` não significa 10% de ataques, nem impõe a mesma fração de
anomalias em conjuntos distintos do treinamento. Score não é probabilidade.

## 3. Resultados principais (200 casos rotulados)

### 3.1. Matriz de confusão

| Rótulo contextual | Sinalizado | Não sinalizado | Total |
|---|---:|---:|---:|
| Atípico (1) | TP = 76 | FN = 24 | 100 |
| Típico (0) | FP = 76 | TN = 24 | 100 |
| **Total** | **152** | **48** | **200** |

### 3.2. Métricas globais

| Indicador | Cálculo / valor | Resultado |
|---|---|---:|
| Accuracy | 100/200 | 50,00% |
| Precision | 76/152 | 50,00% |
| Recall | 76/100 | 76,00% |
| F1 | 152/252 | 0,603175 |
| FPR | 76/100 | 76,00% |
| FNR | 24/100 | 24,00% |
| ROC-AUC | ranking de scores | 0,518400 |
| Average Precision | curva precisão-recall | 0,511279 |
| Fração sinalizada | 152/200 | 76,00% |

Scores brutos: mínimo -0,09924704029003184; mediana -0,05571397107185083;
máximo 0,06147494387870778. ROC-AUC próxima de 0,5 e Average Precision próxima
da proporção positiva (0,5) indicam discriminação contextual limitada neste
conjunto. As previsões não devem ser tratadas como verdade de ataque ou incidente.

### 3.3. Metas preliminares de pesquisa

| Métrica | Meta | Observado | Atingida? |
|---|---:|---:|---|
| Precision | ≥ 90% | 50% | Não |
| Recall | ≥ 90% | 76% | Não |
| F1 | ≥ 0,90 | 0,603175 | Não |
| FPR | ≤ 5% | 76% | Não |

As metas não são requisitos para ocultar resultados negativos. A conclusão
metodológica do estudo não equivale ao cumprimento de metas de desempenho.

## 4. Resultados por regra e família

| Regra | n | TP | TN | FP | FN | Accuracy | Precision | Recall | F1 | FPR | FNR | ROC-AUC | AP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CSAI-001 | 40 | 0 | 20 | 0 | 20 | 0,50 | indef. | 0,00 | 0,00 | 0,00 | 1,00 | 0,50 | 0,50 |
| CSAI-002 | 40 | 16 | 4 | 16 | 4 | 0,50 | 0,50 | 0,80 | 0,615385 | 0,80 | 0,20 | 0,66 | 0,664286 |
| CSAI-003 | 60 | 30 | 0 | 30 | 0 | 0,50 | 0,50 | 1,00 | 0,666667 | 1,00 | 0,00 | 0,50 | 0,50 |
| CSAI-004 | 60 | 30 | 0 | 30 | 0 | 0,50 | 0,50 | 1,00 | 0,666667 | 1,00 | 0,00 | 0,50 | 0,50 |

A precisão de CSAI-001 é indefinida (`null`), pois nenhum caso foi sinalizado.
CSAI-003 e CSAI-004 sinalizaram todos os casos, inclusive os típicos; recall de
100% nessas regras não demonstra capacidade de distinguir contextos. CSAI-002
apresentou alguma discriminação por score (ROC-AUC 0,66), mas sua decisão no
limiar original ainda obteve acurácia de 50%.

### 4.1. Famílias de cenário

| Família | n | TP | TN | FP | FN |
|---|---:|---:|---:|---:|---:|
| desvio_ativo | 15 | 15 | 0 | 0 | 0 |
| desvio_contas | 10 | 8 | 0 | 0 | 2 |
| desvio_horario | 10 | 0 | 0 | 0 | 10 |
| desvio_janela | 30 | 30 | 0 | 0 | 0 |
| desvio_origem | 10 | 8 | 0 | 0 | 2 |
| desvio_processo | 15 | 15 | 0 | 0 | 0 |
| desvio_rotina | 10 | 0 | 0 | 0 | 10 |
| rotina_autenticacao | 10 | 0 | 10 | 0 | 0 |
| rotina_exercicio | 25 | 0 | 2 | 23 | 0 |
| rotina_integracao | 10 | 0 | 2 | 8 | 0 |
| rotina_sensor | 15 | 0 | 0 | 15 | 0 |
| rotina_simulador | 15 | 0 | 0 | 15 | 0 |
| rotina_telemetria | 15 | 0 | 0 | 15 | 0 |

Cada família contém somente uma classe neste dataset; não interpretar resultados
por família como discriminação entre classes. O relatório registra `null` para
ROC-AUC e AP nessas condições e para razões com denominador zero.

## 5. Casos de desafio (40 sem rótulo conclusivo)

| Regra | Casos | Sinalizados | Fração |
|---|---:|---:|---:|
| CSAI-001 | 10 | 0 | 0% |
| CSAI-002 | 10 | 8 | 80% |
| CSAI-003 | 10 | 10 | 100% |
| CSAI-004 | 10 | 10 | 100% |
| **Total** | **40** | **28** | **70%** |

| Família de desafio | Casos | Sinalizados |
|---|---:|---:|
| categoria_contexto | 8 | 6 |
| contexto_ausente | 8 | 4 |
| contexto_conflitante | 8 | 6 |
| severidade_contexto | 8 | 6 |
| telemetria_incompleta | 8 | 6 |

Os 28 casos sinalizados não são 28 acertos. Os desafios foram excluídos das
métricas de classificação. A avaliação mostra a resposta do modelo a entradas
com contexto ambíguo ou insuficiente, mas não comprova sua capacidade de
identificar incerteza. A revisão humana permanece necessária.

## 6. Auditoria das características e limite de discriminação

| Indicador | Resultado |
|---|---:|
| Vetores distintos no conjunto principal | 10 |
| Vetores distintos nos 240 casos | 11 |
| Casos principais repetidos além da primeira ocorrência de cada vetor | 190 |
| Vetores principais com os dois rótulos | 6 |
| Casos nesses vetores | 184/200 (92%) |
| Máximo de acertos por maioria em cada vetor | 108/200 (54%) |
| Vetores de treinamento distintos reconstruídos | 38 |
| Casos principais coincidentes com vetores de treinamento reconstruídos | 180/200 (90%) |
| Vetores principais distintos coincidentes | 6/10 (60%) |
| Desafios coincidentes | 32/40 (80%) |

A auditoria de coincidência utiliza a reconstrução da distribuição sintética
registrada no código, não um corpus real de treinamento. Coincidência entre
vetores discretos, isoladamente, não demonstra vazamento de dados.

### 6.1. Distribuição por vetor principal

A ordem das cinco colunas abaixo corresponde à ordem de `FEATURE_NAMES`.

| Evidências | Sev. alta | Auth | OT | Malware | Típicos | Atípicos | Máx. acertos |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 | 1 | 30 | 30 | 30 |
| 1 | 1 | 0 | 1 | 0 | 30 | 30 | 30 |
| 4 | 1 | 1 | 0 | 0 | 4 | 4 | 4 |
| 5 | 0 | 1 | 0 | 0 | 20 | 20 | 20 |
| 5 | 1 | 1 | 0 | 0 | 4 | 0 | 4 |
| 6 | 1 | 1 | 0 | 0 | 4 | 4 | 4 |
| 7 | 1 | 1 | 0 | 0 | 4 | 0 | 4 |
| 8 | 1 | 1 | 0 | 0 | 4 | 4 | 4 |
| 12 | 1 | 1 | 0 | 0 | 0 | 4 | 4 |
| 16 | 1 | 1 | 0 | 0 | 0 | 4 | 4 |
| **Total** | | | | | **100** | **100** | **108** |

Para cada vetor distinto `v`, uma função determinística de `v` só pode produzir
uma classe. O melhor resultado retrospectivo possível é
`sum(max(n_tipico(v), n_atipico(v))) / 200 = 108/200 = 0.54`.

Esse teto é descritivo e específico deste conjunto e representação. Não é uma
estimativa de generalização, um score medido do Isolation Forest ou um teto
para modelos com características adicionais. Como usa os rótulos de avaliação,
não constitui um classificador a ser treinado ou selecionado para produção.

Os parâmetros do motor fixam a representação dos casos CSAI-001, CSAI-003 e
CSAI-004 neste desenho. Alterar apenas o limiar ou hiperparâmetros sem enriquecer
a representação não permite distinguir dois casos com o mesmo vetor. Logo,
aumentar a acurácia contextual para 90% neste conjunto exige mudar a informação
disponível ou a tarefa; não basta ajustar o algoritmo.

## 7. Rastreabilidade e repetibilidade

| Evidência | Registro |
|---|---|
| Workflow | Avaliacao experimental do Isolation Forest #1 |
| Execução | [49357496183](https://github.com/Janice977/cybershield-ai/actions/runs/49357496183) |
| Commit executado (registrado) | `54787fbf0835b9551a5ed21077bb83608825b558` |
| Branch | `main` |
| Resultado do workflow | Success; 38 segundos |
| Artefato | [16793675530](https://github.com/Janice977/cybershield-ai/actions/runs/49357496183/artifacts/16793675530) |
| Commit de integração do relatório | `1576b7d` (PR #31) |
| Retenção configurada do artefato | 30 dias |

SHA-256 (hexadecimal):

```text
Dataset congelado:
f010aff653f4506b0d07acea5ad4878f353c93b4013ace813361f04bb9d67bc1
Relatório original e repetição:
ec09770990a1ea3d4f24624ee578fbfb97102adfad4b10e725d700c7932c6346
ZIP do artefato:
9f7fc29ec5e1849b9d0367e1832372bf1711ae7dda341c7030122490d8b3dcbd
Arquivo-fonte src/anomaly.py (registrado pelo avaliador):
2cb4e39e93325b61c57257965b25fdfeff66bc6e9bc095b90c48fb00ba2d337a
```

O ZIP contém o relatório original, `anomaly_evaluation_repeat.json`,
`dependencies.txt`, `report-sha256.txt` e `reproducibility.txt`. A leitura local
verificou o CRC do ZIP, recalculou os hashes do ZIP, dataset e relatórios,
confirmou a igualdade byte a byte dos dois relatórios e do JSON baixado antes
do merge do PR #31. Foram recalculadas as contagens, ROC-AUC, AP e o teto
empírico a partir dos resultados individuais. Não houve nova execução local
do modelo nesta revisão documental. O arquivo na `main` pós-merge não foi
baixado novamente para uma conferência independente de seu hash.

O registro de repetibilidade contém:

```text
PASS: byte-identical reports from two separate processes in the same environment.
```

A comparação byte a byte adotada pelo workflow foi mais estrita que a tolerância
numérica de 1e-10 proposta no protocolo. Não foi realizada comparação entre
versões de Python, plataformas, sementes ou ambientes distintos. O hash do
arquivo-fonte do modelo e o commit de execução foram registrados, mas a
igualdade de `src/anomaly.py` com a tag oficial v3.4.0 não foi verificada
independentemente nesta revisão.

### 7.1. Ambiente observado no relatório

| Componente | Versão |
|---|---|
| Python | 3.12.16 |
| NumPy | 2.5.5 |
| scikit-learn | 1.10.0 |
| SciPy | 1.18.1 |
| joblib | 1.6.0 |
| threadpoolctl | 3.8.0 |
| Plataforma | Linux-7.0.0-1020-azure-x86_64-with-glibc2.43 |

O workflow registra a lista completa de dependências no artefato. A instalação
por `requirements.txt` e o runner `ubuntu-latest` podem variar em futuras
execuções; não se garante reprodução bit a bit fora das condições observadas.
Preservar o ZIP original e seu manifesto de dependências além da retenção do
GitHub é recomendado.

### 7.2. Reexecução sem sobrescrever a baseline

Na raiz do repositório, em ambiente apropriado, use um caminho de saída novo:

```bash
python -m src.anomaly_evaluation \
  --dataset data/anomaly_evaluation_v1.0.0.json \
  --output /tmp/cybershield-anomaly-recheck.json \
  --commit "$(git rev-parse HEAD)"
```

O exemplo é para Bash/Linux. O parâmetro `--commit` registra o checkout atual;
para repetir a referência histórica, use o commit original e as dependências
registradas, preferencialmente em um checkout separado. Metadados de commit ou
ambiente diferentes também podem alterar o SHA-256 sem alterar as previsões.
**Não execute o avaliador sem `--output` explícito em um checkout que contenha
 a baseline:** seu caminho padrão é o relatório versionado, e a implementação
 atual permite sobrescrevê-lo. O workflow usa diretório temporário e não comete
 os arquivos de saída. Recomenda-se proteção adicional contra sobrescrita em
 alteração futura, com testes próprios; nenhum código foi alterado neste documento.

## 8. Limitações e ameaças à validade

- Dados inteiramente sintéticos, sem avaliação com logs operacionais, usuários
  reais ou validação externa; nenhuma extrapolação de precisão ou FPR para SOC.
- Rótulos contextuais definidos pelos autores, com distribuição de treinamento
  conhecida; não há confirmação de revisão independente ou de verdade de ataque.
- Dependência entre casos que compartilham vetores; 200 casos não correspondem a
  200 padrões independentes. Não foram estimados intervalos de confiança.
- O experimento é condicionado à geração de alertas pelo motor e não mede
  cobertura de ameaças sem alerta, nem desempenho de detecção de ataques.
- A representação não inclui contexto operacional, histórico ou identidade
  temporal e comportamental suficiente; o modelo não distingue vetores iguais.
- Não há ensaio de estabilidade multissemente, robustez a mudanças de ambiente,
  validação de calibração de risco nem evidência de prontidão operacional.
- Não confundir esta baseline com a avaliação histórica do motor de regras.

## 9. Recomendações para v3.5.0

1. Preservar o dataset v1.0.0 e o relatório original como histórico de referência.
   Não reclassificar casos ou ajustar o modelo para melhorar métricas retrospectivas.
2. Formular hipóteses de características temporais, comportamentais e contextuais
   relevantes por categoria, com minimização de dados e disponibilidade no momento
   da decisão. Não usar rótulos, justificativas ou identificadores de cenário como
   atalhos para o resultado esperado.
3. Separar conjunto de desenvolvimento e novo conjunto congelado de teste;
   documentar a geração, avaliar coincidências e buscar revisão independente.
   Comparar a referência e os candidatos no mesmo novo conjunto, sem seleção de
   hiperparâmetros a partir dele. Avaliar estabilidade em cenários adicionais.
4. Desenvolver explicabilidade fiel às características efetivamente utilizadas,
   comunicar incertezas e diferenciar score, severidade, risco e incidente.
5. Manter revisão humana, operação defensiva e ausência de resposta autônoma.
   Atualizar o Model Card com resultados, limites e usos não recomendados.
6. Melhorar a proteção da baseline e a preservação do ambiente experimental;
   manter relatórios separados da versão de referência e de futuros candidatos.

## 10. Conclusão

A execução científica e a preservação de seus resultados são conquistas de
engenharia e transparência. As métricas não demonstram eficácia contextual
suficiente e não autorizam uso operacional do modelo como decisão de segurança.
O principal resultado é a identificação quantitativa da limitação de
representação, que fundamenta hipóteses futuras para Explainable AI & SOC
Analytics. A atualização do Model Card permanece uma entrega separada.

**Documentos relacionados:** [Protocolo experimental](ANOMALY_EVALUATION_PROTOCOL.md),
[dataset congelado](../data/anomaly_evaluation_v1.0.0.json),
[relatório original](../reports/anomaly_evaluation_v1.0.0.json),
[avaliador](../src/anomaly_evaluation.py),
[testes](../tests/test_anomaly_evaluation.py) e
[workflow experimental](../.github/workflows/anomaly-evaluation.yml).
