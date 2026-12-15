
# CyberShield AI — Model Card

## 1. Identificação do modelo

| Informação | Descrição |
|---|---|
| Projeto | CyberShield AI Community |
| Autora | Janice Lira dos Santos |
| Modelo | Isolation Forest |
| Categoria | Machine Learning não supervisionado |
| Implementação | Scikit-learn |
| Módulo | src/anomaly.py |
| Versão do Model Card | 1.2.0 |
| Data da revisão | 15/12/2026 |
| Primeira edição | 10/12/2026 |
| Estado | Experimental e educacional |
| Licença do projeto | MIT |
| Release oficial vigente | v3.4.0 |
| Revisão documental de destino | v3.5.0 (em desenvolvimento) |
| Versão do motor registrada na avaliação | v3.4.0 |
| Baseline experimental da IA | v1.0.0 |
| Camada de explicabilidade | src/explainability.py |
| Método XAI | reference_block_perturbation_v1 |
| Esquema da explicação e baseline XAI | 1.0.0 |

## 2. Finalidade

O modelo Isolation Forest integra a camada experimental
de inteligência artificial do CyberShield AI.

Sua finalidade é atribuir pontuações de anomalia aos
alertas previamente produzidos pelo motor de regras,
considerando uma distribuição sintética de referência.

O modelo constitui um recurso complementar de análise
e exploração de anomalias. A camada XAI permite examinar a sensibilidade
local do score a uma referência sintética fixa, sem modificar o modelo
ou ampliar sua finalidade.

Não representa um mecanismo independente de confirmação
de ataques ou incidentes de segurança.

## 3. Uso pretendido

O modelo destina-se a:

- Pesquisa exploratória em segurança cibernética.
- Educação e capacitação em inteligência artificial.
- Laboratórios de segurança da informação.
- Demonstrações controladas de análise de alertas.
- Investigação de técnicas de detecção de anomalias.
- Experimentação de recursos auxiliares para triagem SOC.
- Desenvolvimento colaborativo de software defensivo.

## 4. Usos não autorizados pela finalidade do projeto

O modelo não deve ser utilizado como:

- Sistema autônomo de confirmação de ataques.
- Estimador de probabilidade de comprometimento.
- Mecanismo exclusivo de decisão em incidentes.
- Ferramenta autônoma de bloqueio de usuários.
- Sistema automatizado de punição ou vigilância.
- Mecanismo de controle de equipamentos industriais.
- Substituto de analistas de segurança.
- Solução validada para ambientes críticos de produção.

O resultado experimental não constitui evidência
suficiente para decisões que possam afetar pessoas,
organizações ou infraestruturas críticas.

## 5. Arquitetura

O modelo opera sobre alertas previamente gerados
pelo motor de regras do CyberShield AI.

Fluxo:

1. Recebimento de eventos.
2. Normalização dos dados.
3. Aplicação das regras de detecção.
4. Geração de alertas.
5. Extração de características dos alertas.
6. Aplicação do Isolation Forest.
7. Geração da pontuação experimental.
8. Registro dos resultados.
9. Explicação local opcional de um alerta, utilizando o mesmo modelo.
10. Revisão humana, conforme a política de uso.

O modelo não executa ações de resposta automatizada. A explicação é
uma camada complementar; não realimenta o detector, não altera a
severidade e não modifica os alertas ou os relatórios originais.

## 6. Configuração técnica

| Parâmetro | Valor |
|---|---:|
| Algoritmo | Isolation Forest |
| Amostras sintéticas | 500 |
| Número de árvores | 100 |
| Contamination | 0.1 |
| Random state | 42 |
| Seed do gerador NumPy | 42 |
| Número de features | 5 |
| Cache do modelo | 1 instância |

A implementação utiliza NumPy e Scikit-learn.

O modelo de referência é ajustado durante a execução
e reutilizado por meio de cache em memória.

Não há treinamento contínuo com dados operacionais
no módulo atual.

## 7. Dados de treinamento

O modelo é ajustado exclusivamente com 500 vetores
sintéticos gerados internamente.

Não são utilizados registros reais de incidentes,
dados pessoais de treinamento ou informações
provenientes de ambientes SOC de produção.

A geração sintética utiliza:

- Distribuição de Poisson para quantidade de evidências,
  com parâmetro lambda igual a 2.
- Limitação da quantidade de evidências entre 0 e 100.
- Distribuição binomial para severidade alta,
  com probabilidade igual a 0.15.
- Distribuição categórica para os grupos de regras.

Probabilidades configuradas para as categorias:

| Categoria | Probabilidade sintética |
|---|---:|
| Autenticação | 75% |
| Segurança OT | 15% |
| Malware | 10% |

Essas probabilidades são parâmetros artificiais
de geração de dados.

Não representam frequências observadas em ambientes reais
nem estimativas de prevalência de ataques.

## 8. Características de entrada

| Feature | Tipo | Descrição |
|---|---|---|
| evidence_count | Numérico | Quantidade de evidências entre 0 e 100 |
| severity_high | Binário | Indicador de severidade igual a high |
| rule_auth | Binário | Indicador das regras CSAI-001 ou CSAI-002 |
| rule_ot | Binário | Indicador da regra CSAI-003 |
| rule_malware | Binário | Indicador da regra CSAI-004 |

As características são convertidas em vetores
numéricos de dimensão fixa.

Identificadores de entidades não são utilizados
como características de treinamento do modelo atual.

A regra de autenticação agrupa duas regras distintas,
o que limita a diferenciação entre força bruta
e pulverização de senhas.

## 9. Informações de saída

O módulo retorna metadados associados aos alertas.

| Campo | Finalidade |
|---|---|
| rule_id | Identificação da regra |
| entity | Entidade associada ao alerta |
| anomaly_score | Pontuação experimental |
| demo_anomaly | Indicador experimental de anomalia |
| features | Características utilizadas |
| disclaimer | Aviso sobre limitações do modelo |

A pontuação é obtida por meio de decision_function
e arredondada para cinco casas decimais.

O indicador demo_anomaly é verdadeiro quando
a previsão do Isolation Forest é igual a -1.

Pontuações negativas na função de decisão indicam
anomalias segundo a referência experimental.

A classificação utiliza a previsão original do modelo,
não o valor arredondado apresentado ao usuário.

O anomaly_score não é uma probabilidade de ataque
nem uma medida calibrada de risco operacional.

## 10. Interpretação dos resultados

Uma anomalia representa uma observação considerada
atípica em relação à distribuição sintética utilizada.

Uma observação atípica não implica atividade maliciosa.

Uma observação considerada normal não comprova
ausência de atividade maliciosa.

O parâmetro contamination igual a 0.1 participa
da definição do limiar experimental do modelo.

Esse parâmetro não representa uma taxa real de ataques
nem estabelece que exatamente 10% dos alertas
operacionais serão classificados como anômalos.

## 11. Avaliação de desempenho

Em 14/12/2026 foi concluída a primeira avaliação experimental específica
do Isolation Forest, com o protocolo e o dataset v1.0.0. O modelo permanece
experimental e não possui validação independente em dados operacionais
representativos.

### 11.1. Escopo e metodologia

- Unidade de avaliação: um alerta-alvo por cenário sintético.
- 240 casos: 200 principais (100 típicos e 100 atípicos) e 40 desafios
  sem rótulo conclusivo.
- Rótulos contextuais `0` (típico), `1` (atípico) e `null` (desafio).
- Os rótulos são predefinidos no dataset e não são entradas do modelo.
- Referência de treinamento: 500 vetores sintéticos, sem reajuste com
  os casos de avaliação.
- Motor de regras: janela de 10 minutos, limiar de cinco falhas e quatro
  contas distintas.
- Decisão experimental: `predict == -1`; ROC-AUC e Average Precision
  calculadas com o negativo do score bruto de `decision_function`.

O conjunto mede discriminação entre contextos sintéticos predefinidos,
não a detecção de ataques, a raridade estatística como verdade de referência
ou a eficácia do motor de regras. Não há comprovação de revisão externa
dos rótulos. A separação das receitas de avaliação do treinamento sintético
não equivale a independência estatística nem a validação externa.

### 11.2. Métricas globais — 200 casos principais

| Indicador | Resultado |
|---|---:|
| Accuracy | 50,00% |
| Precision | 50,00% |
| Recall | 76,00% |
| F1-Score | 60,3175% |
| Taxa de falsos positivos (FPR) | 76,00% |
| Taxa de falsos negativos (FNR) | 24,00% |
| ROC-AUC | 0,518400 |
| Average Precision | 0,511279 |
| Fração sinalizada | 76,00% |
| Robustez operacional | Não avaliada |
| Calibração de probabilidades | Não aplicável |

| Rótulo contextual | Sinalizado | Não sinalizado | Total |
|---|---:|---:|---:|
| Atípico | TP = 76 | FN = 24 | 100 |
| Típico | FP = 76 | TN = 24 | 100 |
| Total | 152 | 48 | 200 |

A acurácia de 50% coincide com a referência trivial de classe constante
neste conjunto balanceado. A ROC-AUC próxima de 0,5 e a Average Precision
próxima da proporção positiva de 0,5 indicam discriminação contextual limitada.
As metas preliminares de precisão e recall de pelo menos 90%, F1 de pelo
menos 0,90 e FPR de no máximo 5% não foram atingidas.

### 11.3. Resultados por regra

| Regra | Casos | TP | TN | FP | FN | Accuracy | Recall | FPR | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CSAI-001 | 40 | 0 | 20 | 0 | 20 | 50% | 0% | 0% | 0,50 |
| CSAI-002 | 40 | 16 | 4 | 16 | 4 | 50% | 80% | 80% | 0,66 |
| CSAI-003 | 60 | 30 | 0 | 30 | 0 | 50% | 100% | 100% | 0,50 |
| CSAI-004 | 60 | 30 | 0 | 30 | 0 | 50% | 100% | 100% | 0,50 |

A precisão de CSAI-001 é indefinida, pois não houve sinalizações.
As regras CSAI-003 e CSAI-004 tiveram todos os casos sinalizados,
inclusive os típicos. O recall de 100% nessas regras não demonstra
capacidade de discriminar contextos.

### 11.4. Casos de desafio

Dos 40 casos sem rótulo conclusivo, 28 foram sinalizados (70%) e 12
não foram sinalizados. Por regra, as contagens de sinalizações foram
0/10, 8/10, 10/10 e 10/10, respectivamente.

Esses casos não integram as métricas de classificação. Uma sinalização
não constitui acerto, nem demonstra capacidade de reconhecer incerteza.

### 11.5. Limitações da representação

| Indicador | Resultado |
|---|---:|
| Vetores distintos nos casos principais | 10 |
| Vetores principais com rótulos conflitantes | 6 |
| Casos principais nesses vetores | 184/200 (92%) |
| Máximo retrospectivo de acertos por vetor | 108/200 (54%) |
| Casos principais coincidentes com vetores sintéticos de treinamento reconstruídos | 180/200 (90%) |

Para cada vetor `v`, um classificador determinístico que recebe somente
as cinco características atuais produz a mesma classe para entradas iguais.
O máximo retrospectivo de acertos, obtido pela soma da classe majoritária
em cada vetor, é `108/200 = 0,54`.

Esse limite é empírico e específico deste dataset e dos seus rótulos.
Não é uma métrica observada do Isolation Forest, nem um limite de
generalização ou de modelos com outras características. Não é um
procedimento de treinamento ou seleção de modelo para produção.

Alterar somente hiperparâmetros ou o limiar, mantendo a mesma representação
e os mesmos casos, não resolve os conflitos entre entradas idênticas.
A coincidência de vetores discretos com o treinamento reconstruído não
constitui, isoladamente, evidência de vazamento de dados.

### 11.6. Distinção da avaliação do motor de regras

A avaliação científica v1.0.0 do motor de regras permanece separada.
Seus resultados históricos de 50% não podem ser atribuídos ao Isolation
Forest. A coincidência numérica de acurácia entre os dois experimentos
não implica equivalência de metodologia, tarefa ou desempenho.

Referências:

- [Scientific Detection Evaluation](EVALUATION.md)
- [Protocolo de avaliação da IA](ANOMALY_EVALUATION_PROTOCOL.md)
- [Resultados experimentais da IA](ANOMALY_EVALUATION_RESULTS.md)
- [Dataset sintético v1.0.0](../data/anomaly_evaluation_v1.0.0.json)
- [Relatório da baseline da IA](../reports/anomaly_evaluation_v1.0.0.json)

A avaliação experimental foi concluída, mas o desempenho contextual
observado é insuficiente para sustentar uma ampliação da finalidade
ou alegações de eficácia operacional.

## 12. Transparência e explicabilidade

A exposição das cinco features, da identificação da regra, do score,
do indicador de anomalia e das limitações permite inspecionar as entradas
e saídas do modelo. O registro da pontuação integra a trilha de
processamento. Essa inspeção não constitui, por si só, atribuição causal.

A etapa 11.3 acrescentou uma camada de explicabilidade experimental,
implementada em [src/explainability.py](../src/explainability.py), sem
alterar `src/anomaly.py`. A auditoria dos vetores da seção 11.5 permanece
válida: explicabilidade não recupera contexto ausente nas features.

### 12.1. Método e referência

| Item | Configuração |
|---|---|
| Método | `reference_block_perturbation_v1` |
| Esquema da saída | `1.0.0` |
| Unidade | Um alerta existente, gerado pelo motor de regras |
| Referência fixa | `[2, 0, 1, 0, 0]` na ordem das cinco features da seção 8 |
| Score da referência no experimento | `0.19872188844777788` |
| Contrastes por alerta válido | 3 |
| Tolerância absoluta | `1e-12` |
| Modelo | A mesma instância de referência do Isolation Forest |

Cada contraste parte do vetor observado, substituindo apenas um bloco
pelos valores correspondentes da referência:

| Bloco | Substituição |
|---|---|
| `evidence_count` | Contagem igual a 2 |
| `severity_high` | Indicador igual a 0 |
| `rule_category` | Bloco categórico completo igual a `[1, 0, 0]` |

A substituição categórica mantém a codificação one-hot. Os contrastes
não são cumulativos. A referência foi definida previamente no protocolo;
não representa um alerta operacional validado.

`delta = score_hipotetico - score_original`.

- Delta positivo: menor atipicidade do vetor hipotético segundo o modelo.
- Delta negativo: maior atipicidade do vetor hipotético segundo o modelo.
- Valor absoluto de delta até `1e-12`: mudança não detectável nesta comparação.

O score integral de `decision_function` é usado no cálculo. O indicador
experimental deriva de `predict`, e não do score arredondado mostrado na
interface. A proximidade do limiar zero não constitui incerteza
probabilística calibrada.

O método não é SHAP, LIME, atribuição causal ou decomposição aditiva.
Os deltas não devem ser somados nem interpretados como percentuais de
importância, causas de ataques ou instruções para mudar a prioridade.

### 12.2. Contrato de saída e tratamento de incertezas

A explicação contém método, versão de esquema, identificador do alerta,
status, motivo de indisponibilidade, vetor observado, referência, scores,
classificações, suporte sintético, contrastes, limitações e indicação de
revisão humana. O identificador permite associação ao alerta original,
não constitui anonimização e deve ser protegido quando aplicável.

O explicador valida o identificador, as regras CSAI-001 a CSAI-004,
a severidade medium/high e a contagem inteira não negativa. O vetor
resultante deve satisfazer o domínio das features e a categoria one-hot.
A limitação da contagem a 100 é sinalizada quando ocorre.

Entradas inválidas produzem `status=unavailable`, motivo explícito,
scores nulos e nenhuma explicação inventada. Erros de cálculo não são
convertidos em resultados de sucesso. A interface trata as exceções de
cálculo previstas e conserva a triagem original.

O suporte sintético significa coincidência exata com pelo menos um dos
500 vetores reconstruídos a partir do gerador original. A ausência dessa
coincidência exige cautela, mas não invalida automaticamente a matemática.
A presença de suporte não comprova plausibilidade operacional, confiança,
probabilidade de ataque ou adequação para um contexto real.

### 12.3. Avaliação experimental de XAI

Em 14/12/2026, duas execuções manuais do workflow dedicado avaliaram o
conjunto congelado de 240 casos (200 principais e 40 desafios), com três
contrastes por caso. As métricas seguintes foram conferidas nos relatórios
fornecidos e não representam uma nova avaliação de detecção de ataques.

| Indicador | Resultado |
|---|---:|
| Explicações disponíveis | 240/240 (100%) |
| Casos sem falhas nas verificações | 240/240 (100%) |
| Contrastes válidos | 720/720 (100%) |
| Correspondência dos scores históricos (tolerância de 1e-12) | 240/240 (100%) |
| Correspondência das classificações históricas | 240/240 (100%) |
| Vetores observados com suporte exato | 212/240 (88,33%) |
| Contrastes com suporte exato | 678/720 (94,17%) |
| Contrastes sem suporte exato | 42/720 (5,83%) |
| Mudanças hipotéticas de classificação | 324/720 (45%) |
| Deltas sem mudança detectável | 150/720 (20,83%) |
| Grupos de vetores observados idênticos | 11 |

| Regra | Casos | Contrastes válidos | Suporte exato | Mudanças de classe |
|---|---:|---:|---:|---:|
| CSAI-001 | 50 | 150/150 | 150/150 (100%) | 0 |
| CSAI-002 | 50 | 150/150 | 108/150 (72%) | 44 |
| CSAI-003 | 70 | 210/210 | 210/210 (100%) | 140 |
| CSAI-004 | 70 | 210/210 | 210/210 (100%) | 140 |

Todos os 42 contrastes sem suporte exato e os 28 vetores observados sem
suporte pertencem à CSAI-002. O achado evidencia uma limitação da amostra
sintética, sem implicar erro de cálculo ou prevalência operacional.

O relatório registra `passed=true`, `files_unchanged=true` e
`same_environment_no_regression=true`. Os critérios automatizados se
aplicam aos casos históricos válidos; entradas inválidas, limites e
privacidade são também tratados por testes específicos. A aprovação dos
workflows não constitui auditoria independente da qualidade das explicações.

A acurácia contextual de 50%, o FPR de 76% e o limite empírico de 54%
da seção 11 permanecem inalterados. Não há demonstração de aumento de
precisão, diminuição de falsos positivos ou utilidade comprovada em SOC.

Referências:

- [Protocolo XAI](XAI_PROTOCOL.md)
- [Resultados experimentais de XAI](XAI_EVALUATION_RESULTS.md)
- [Baseline XAI v1.0.0](../reports/xai_evaluation_v1.0.0.json)
- [Avaliador de XAI](../src/xai_evaluation.py)
- [Testes do explicador](../tests/test_explainability.py)
- [Testes do avaliador](../tests/test_xai_evaluation.py)

### 12.4. Integração e validação funcional no Streamlit

O painel de XAI foi integrado a `app.py` pelo PR #40 (merge `9494f62`).
A interface pública exibe a versão vigente v3.4.0 durante o desenvolvimento
da v3.5.0. A explicação é calculada sob demanda para um alerta selecionado
por posição e regra, sem incluir a entidade no seletor de XAI. O painel
exibe scores, classificação, características, referência, contrastes,
gráfico de deltas, suporte sintético e avisos de limitações e revisão humana.
A explicação não integra os relatórios ou a trilha de processamento
existentes nesta etapa. Não há novo exportador XAI na interface.

Em 15/12/2026, foram fornecidas capturas do painel e conteúdo da demonstração
pública, com 12 eventos válidos, quatro alertas e três de severidade alta.
As quatro pontuações e os 12 contrastes exibidos foram confrontados com a
baseline, respeitando o arredondamento de apresentação:

| Regra | Score original (aprox.) | Delta evidências | Delta severidade | Delta categoria |
|---|---:|---:|---:|---:|
| CSAI-001 | 0,061475 | 0,1372 | 0,0000 | 0,0000 |
| CSAI-002 | 0,051892 | 0,0341 | 0,0878 | 0,0000 |
| CSAI-003 | -0,055714 | 0,0089 | 0,1346 | 0,0884 |
| CSAI-004 | -0,099247 | 0,0130 | 0,1741 | 0,1319 |

A classificação demonstrativa permaneceu não sinalizada para CSAI-001 e
CSAI-002, e sinalizada para CSAI-003 e CSAI-004. Os 12 contrastes exibidos
indicaram suporte sintético. As capturas sustentam a coerência numérica
na precisão exibida, não igualdade de ponto flutuante entre ambientes.

A escala do gráfico CSAI-002 apareceu parcialmente recortada em uma
captura; a confirmação final da usuária foi geral, sem nova imagem
específica desse gráfico. Downloads existentes, desativação dos uploads
públicos e ocultação do painel ao desmarcar a opção foram confirmados
por relato geral da usuária, não por teste independente nesta revisão.
A revisão visual específica da escala pode ser repetida sem alterar o
modelo. Não foram realizados testes de invasão, acessibilidade, carga,
navegadores ou utilidade para analistas nesta validação.

O workflow de testes #111, a análise Bandit #66 e a avaliação de regras
#72 foram registrados como bem-sucedidos após o merge do PR #40. Isso
complementa, mas não substitui, a observação funcional do painel.

## 13. Limitações conhecidas

- Treinamento exclusivamente sintético.
- Ausência de validação em ambientes reais.
- Número reduzido de características.
- Distribuições artificiais de referência.
- Ausência de contexto temporal direto nas features.
- Dependência dos alertas produzidos pelas regras.
- Dependência da qualidade da telemetria.
- Ausência de avaliação de generalização.
- Ausência de monitoramento de model drift.
- Ausência de avaliação independente de robustez.
- Ausência de calibração probabilística.
- Falsos positivos e falsos negativos observados na avaliação contextual
  sintética (FPR de 76% e FNR de 24%).
- Colisões entre vetores de alertas com rótulos contextuais distintos.
- Limite empírico de 54% de acurácia para classificadores determinísticos
  restritos às cinco características neste conjunto.
- Repetibilidade confirmada apenas no ambiente da execução de referência.
- Ausência de detecção de eventos que não geraram alertas.
- Sensibilidade XAI dependente da referência fixa e dos blocos escolhidos.
- Ausência de atribuição causal, decomposição aditiva e incerteza calibrada.
- 42/720 contrastes e 28/240 vetores observados sem suporte exato na amostra sintética.
- Ausência de validação de utilidade das explicações para analistas SOC.
- A demonstração visual cobre quatro alertas, não todos os estados da interface.

O modelo permanece classificado como experimental.

## 14. Riscos e impactos potenciais

| Risco | Impacto potencial |
|---|---|
| Falso positivo | Investigação desnecessária |
| Falso negativo | Anomalia relevante não sinalizada |
| Automação excessiva | Decisões inadequadas |
| Viés sintético | Resultados pouco representativos |
| Metadados incorretos | Pontuações inadequadas |
| Model drift | Perda de adequação da referência |
| Interpretação incorreta | Confusão entre anomalia e ataque |
| Exposição de entidades | Impactos sobre privacidade |
| Alteração de dependências | Variação de resultados |
| Colisão de características | Contextos distintos recebem a mesma decisão |
| Confiança excessiva no recall | Sinalização indiscriminada pode ocultar baixa discriminação |
| Ajuste ao conjunto congelado | Estimativa otimista e perda da validade de avaliação futura |
| Sobrescrita de baseline | Perda de rastreabilidade das evidências |
| Interpretação causal de contrastes XAI | Alterações indevidas de prioridade ou confiança |
| Suporte sintético confundido com certeza | Generalização injustificada a cenários reais |
| Referência fixa e contexto ausente | Explicações insuficientes para decisão operacional |
| Identificador associável na saída XAI | Vinculação a informações pessoais |
| Apresentação gráfica ou arredondamento | Interpretação incorreta da magnitude ou classificação |

Os riscos devem ser considerados antes de qualquer
ampliação da finalidade experimental. As taxas observadas no conjunto
sintético não estimam diretamente riscos ou frequências operacionais.
Os novos achados devem orientar a revisão da [matriz de riscos](RISK_MATRIX.md)
e da [política de IA responsável](RESPONSIBLE_AI_POLICY.md), sem pressupor
que controles adicionais já estejam implementados.

## 15. Privacidade e proteção de dados

O modelo de referência é ajustado exclusivamente
com dados sintéticos.

Identificadores de entidades não integram o vetor
de características utilizado pelo Isolation Forest.

Entretanto, o campo entity é preservado na saída
do módulo para associação com o alerta original.

Esse campo pode conter informações pessoais ou
identificadores sensíveis, dependendo dos dados de entrada.

Por isso, a ausência de dados pessoais no treinamento
não implica ausência de dados pessoais nos relatórios.

O tratamento de dados deve observar:

- Finalidade legítima.
- Necessidade e minimização.
- Controle de acesso.
- Segurança da informação.
- Retenção adequada.
- Anonimização ou pseudonimização quando aplicável.
- Utilização de dados sintéticos ou autorizados.

A saída própria do explicador não inclui o campo `entity`, IPs, contas,
logs ou conteúdo bruto de eventos. O `alert_id` ainda pode ser associável
a registros; não se deve tratar a saída como anônima. O painel de XAI
não exibe esse identificador no seletor. Os demais componentes e relatórios
continuam sujeitos a controles de acesso e minimização. O aplicativo
público deve permanecer com uploads desativados.

A conformidade com a LGPD depende do contexto,
da finalidade e das práticas efetivas de tratamento.

Este documento não constitui certificação de conformidade.

## 16. Supervisão humana

A revisão humana constitui requisito de governança
para a utilização dos resultados experimentais.

O analista deverá considerar:

- Contexto operacional.
- Evidências disponíveis.
- Qualidade das informações.
- Histórico de eventos.
- Criticidade dos ativos.
- Limitações do modelo.
- Necessidade de investigação complementar.

O módulo não implementa, por si só, um mecanismo
de aprovação humana obrigatório.

A supervisão deve ser assegurada pelos processos
e controles de utilização do sistema.

Nenhum alerta deve ser descartado, escalado ou tratado automaticamente
apenas por uma sinalização (ou ausência dela) do Isolation Forest.
A revisão deve considerar o alerta original, a qualidade da evidência
e a ausência de contexto nas características atuais. Os resultados
dos desafios não constituem um indicador calibrado de incerteza.

A XAI indica `human_review_required=true` na saída, mas não impõe
aprovação humana tecnicamente. Os contrastes não justificam, isoladamente,
descartar, escalar, reclassificar, bloquear ou modificar um alerta. A
explicação indisponível não deve impedir acesso às evidências originais.

## 17. Reprodutibilidade

A implementação utiliza seed e random state iguais a 42
para reduzir variações na geração sintética e no ajuste
do modelo.

O modelo utiliza uma configuração explícita de 100 árvores
e uma contaminação de 0.1.

A reprodução dos resultados depende também de:

- Versão do código-fonte.
- Versões do NumPy e Scikit-learn.
- Ambiente de execução.
- Dados de entrada.
- Configuração do modelo.

A equivalência entre ambientes e versões de bibliotecas
deverá ser verificada por testes específicos.

A utilização de seeds fixas não comprova, isoladamente,
reprodutibilidade entre todos os ambientes.

### 17.1. Evidências da primeira avaliação experimental

| Item | Registro |
|---|---|
| Data | 14/12/2026 |
| Workflow | Avaliacao experimental do Isolation Forest #1 |
| Execução | [49357496183](https://github.com/Janice977/cybershield-ai/actions/runs/49357496183) |
| Commit registrado na execução | `54787fbf0835b9551a5ed21077bb83608825b558` |
| Branch | `main` |
| Status | Success (38 segundos) |
| Artefato | [16793675530](https://github.com/Janice977/cybershield-ai/actions/runs/49357496183/artifacts/16793675530) |
| Python | 3.12.16 |
| NumPy | 2.5.5 |
| Scikit-learn | 1.10.0 |
| SciPy | 1.18.1 |
| Joblib | 1.6.0 |
| Threadpoolctl | 3.8.0 |

SHA-256:

```text
Dataset:
f010aff653f4506b0d07acea5ad4878f353c93b4013ace813361f04bb9d67bc1

Relatório original e repetição:
ec09770990a1ea3d4f24624ee578fbfb97102adfad4b10e725d700c7932c6346

ZIP do artefato:
9f7fc29ec5e1849b9d0367e1832372bf1711ae7dda341c7030122490d8b3dcbd

src/anomaly.py (hash registrado pelo avaliador):
2cb4e39e93325b61c57257965b25fdfeff66bc6e9bc095b90c48fb00ba2d337a
```

Na revisão documental, foram recalculados os hashes do dataset, do ZIP
e dos relatórios, verificado o CRC dos membros do ZIP e confirmada
a igualdade byte a byte dos dois relatórios e da cópia baixada antes
do merge do PR #31. As contagens, ROC-AUC, Average Precision e o limite
de acurácia foram recalculados a partir dos casos registrados.

O workflow registrou `PASS: byte-identical reports from two separate
processes in the same environment.` Isso sustenta a repetibilidade
observada, não a equivalência entre plataformas, dependências ou
versões do modelo. Não houve novo ajuste ou execução local do modelo
nesta revisão. O hash de `src/anomaly.py` foi registrado no relatório;
a identidade do arquivo com a tag oficial v3.4.0 não foi verificada
independentemente. O relatório na main pós-merge também não foi
baixado novamente para verificação de hash nesta revisão.

O relatório histórico foi integrado pelo PR #31 (commit `1576b7d`).
A documentação detalhada foi integrada pelo PR #32 (commit `bbe9607`).
A aprovação dos workflows de integração não equivale a revisão
científica independente.

### 17.2. Preservação da baseline

O caminho de saída padrão do avaliador coincide com o relatório
histórico em `reports/anomaly_evaluation_v1.0.0.json`. Em novas
execuções locais, fornecer explicitamente outro caminho de saída:

```bash
python -m src.anomaly_evaluation --output reports/anomaly_evaluation_new.json
```

Usar um nome ainda não existente para cada execução. Preservar
a baseline original e os metadados da avaliação; nunca substituir
o resultado histórico para favorecer métricas posteriores.

### 17.3. Evidências de repetibilidade e integridade de XAI

| Item | Registro |
|---|---|
| Data do experimento | 14/12/2026 |
| Commit informado pelo workflow | `2280fcb4ab6f935bc123d37f78e733c299f0a62c` |
| Execução #1 | [49381321588](https://github.com/Janice977/cybershield-ai/actions/runs/49381321588), Success, 42 s |
| Execução #2 | [49381430569](https://github.com/Janice977/cybershield-ai/actions/runs/49381430569), Success, 59 s |
| Python | 3.12.16 |
| NumPy / scikit-learn | 2.5.5 / 1.10.0 |
| SciPy / joblib / threadpoolctl | 1.18.1 / 1.6.0 / 3.8.0 |
| Baseline XAI publicada | PR #38, merge `ec2ffb7` |
| Documentação de resultados | PR #39, merge `ebf9752` |

Nesta revisão foram recalculados os SHA-256 dos quatro relatórios contidos
nos dois ZIPs fornecidos, verificado o CRC dos membros e comparados os
JSONs completos. Dentro de cada execução os dois relatórios são idênticos
byte a byte. Entre as execuções, a única diferença estrutural é
`environment.platform` (Linux Azure e Linux AWS). Os dados científicos,
as versões registradas das bibliotecas e os casos e contrastes são iguais.
Não há identidade binária entre as duas execuções nem demonstração de
reprodutibilidade universal entre versões de bibliotecas.

| Evidência | SHA-256 |
|---|---|
| Dataset congelado | `f010aff653f4506b0d07acea5ad4878f353c93b4013ace813361f04bb9d67bc1` |
| Baseline histórica do Isolation Forest | `ec09770990a1ea3d4f24624ee578fbfb97102adfad4b10e725d700c7932c6346` |
| Código original do modelo | `2cb4e39e93325b61c57257965b25fdfeff66bc6e9bc095b90c48fb00ba2d337a` |
| Código do explicador | `85006a5f55f2138e421f840f1c67bdf042f61c4be6e9047ca2eadcbc970df932` |
| Código do avaliador XAI | `cb48137cae9250c4195ca4928fbec28ac80aa83f4fc8748638065fedb9be89fa` |
| Relatórios #1 e baseline XAI baixada | `e6ba70a5f0f9265668f0564475f8175aabd3480b916659754c996e4d31d04958` |
| Relatórios #2 | `a236529a89fde61a7181afc14fd1382691ef9fbfb877fb7a837d4d7feee53f90` |

Os hashes das cópias locais disponíveis dos cinco arquivos de entrada e
código correspondem aos manifestos. O JSON fornecido como download do
GitHub após o PR #38 coincide byte a byte com os dois relatórios da
execução #1 (290.118 bytes, 9.783 linhas). Os manifestos `integrity.txt`
registram preservação das entradas protegidas. Os hashes não constituem
assinatura digital, revisão científica externa ou atestação independente
do repositório remoto. Não houve reexecução do modelo ou da suíte de
testes nesta revisão documental.

### 17.4. Preservação e reexecução de XAI

Executar o [workflow XAI](https://github.com/Janice977/cybershield-ai/actions/workflows/xai-evaluation.yml)
na revisão pretendida ou utilizar um caminho de saída novo, a partir da
raiz do repositório:

```bash
python -m src.xai_evaluation \
  --dataset data/anomaly_evaluation_v1.0.0.json \
  --baseline reports/anomaly_evaluation_v1.0.0.json \
  --output reports/xai_evaluation_experiment_new.json
```

Preservar as duas baselines históricas e os artefatos originais além da
retenção temporária de 30 dias do workflow. Registrar ambiente, commit,
hashes e resultados, inclusive negativos. Não substituir relatórios
históricos para acomodar alterações futuras do modelo ou da referência.

## 18. Segurança e desenvolvimento responsável

O projeto utiliza controles complementares de qualidade
e segurança, incluindo:

- Testes automatizados.
- Auditoria de dependências.
- Análise estática de segurança com Bandit.
- Controle de versão.
- Pull requests.
- Rastreabilidade do processamento.
- Documentação das limitações.

Esses controles não substituem a avaliação específica
do desempenho, da robustez e dos riscos do modelo de IA.

## 19. Monitoramento e evolução futura

Entregas da etapa 11.2 já integradas:

- Protocolo e dataset sintético específico de avaliação (PRs #27 e #28).
- Avaliador e testes específicos (PR #29).
- Workflow dedicado à repetibilidade da avaliação (PR #30).
- Primeira baseline experimental e documentação de resultados
  (PRs #31 e #32).

Entregas XAI da etapa 11.3 já integradas:

- Protocolo experimental (PR #34).
- Explicador e testes específicos (PR #35).
- Avaliador e testes de regressão (PR #36).
- Workflow científico dedicado (PR #37).
- Baseline e documentação de resultados (PRs #38 e #39).
- Painel Streamlit com explicação sob demanda (PR #40).

A revisão do Model Card 1.2.0 documenta essas entregas; a revisão da
matriz de riscos, da política de IA responsável e do roadmap deve refletir
os achados e os limites de evidência antes de fechar a etapa de governança.

Melhorias planejadas ou recomendadas:

- Investigar características temporais, comportamentais e contextuais
  derivadas de evidências disponíveis e autorizadas.
- Testar qualidade, disponibilidade, privacidade e estabilidade das features.
- Separar desenvolvimento e ajuste de um novo conjunto de teste congelado;
  preservar a baseline v1.0.0 como referência histórica, sem tratá-la
  como teste inédito após a análise de seus resultados.
- Avaliar sensibilidade dos parâmetros e robustez, com controles de
  vazamento de rótulos e comparação com referências simples.
- Investigar estabilidade das explicações sob outras referências e
  distribuições, comunicação de incerteza e utilidade para analistas SOC,
  sem atribuições causais não sustentadas.
- Monitorar mudanças nas distribuições e avaliar generalização.
- Manter registro de versões, parâmetros e resultados, inclusive negativos.
- Avaliar privacidade e revisar riscos e impactos antes de ampliar a finalidade.
- Buscar revisão por especialistas e avaliação externa autorizada.

Essas melhorias não devem ser interpretadas como funcionalidades
já implementadas. O experimento sintético não autoriza promoção
do modelo a uma solução operacional.

## 20. Governança e manutenção

O Model Card deverá ser revisado quando ocorrer:

- Alteração do algoritmo.
- Alteração das features.
- Alteração dos parâmetros.
- Introdução de novas fontes de dados.
- Mudança da finalidade do modelo.
- Identificação de novos riscos.
- Realização de novas avaliações experimentais.
- Alteração relevante das dependências.
- Alteração do método XAI, referência, blocos, tolerância ou esquema de saída.
- Novas evidências sobre suporte sintético, interpretação ou riscos da interface.

As alterações deverão ser documentadas e versionadas.

## 21. Conclusão

O Isolation Forest do CyberShield AI é um componente
experimental de análise de anomalias em alertas
de segurança cibernética.

Seu desenvolvimento prioriza transparência,
rastreabilidade, segurança, privacidade,
supervisão humana e reconhecimento das limitações.

O modelo não deve ser interpretado como uma solução
validada para detecção autônoma de ataques.

A primeira baseline experimental v1.0.0 documentou repetibilidade
no ambiente observado, acurácia contextual de 50%, FPR de 76%
e limite empírico de 54% para a representação atual neste conjunto.

A avaliação XAI v1.0.0 confirmou a cobertura dos 240 casos e a validade
dos 720 contrastes nos critérios experimentais implementados. A
reprodutibilidade observada em duas execuções e a coerência visual dos
quatro alertas demonstrativos sustentam a consistência da camada XAI,
não a eficácia operacional ou uma melhoria na precisão do modelo.

O desempenho observado não sustenta ampliação de finalidade.
A evolução do componente deverá ser acompanhada
por avaliação científica independente e práticas
de governança responsável de inteligência artificial.

### Histórico do Model Card

| Versão | Data | Alteração |
|---|---|---|
| 1.0.0 | 10/12/2026 | Documentação inicial do modelo experimental para v3.4.0 |
| 1.1.0 | 14/12/2026 | Inclusão da baseline v1.0.0, limitações observadas, evidências de repetibilidade e recomendações para v3.5.0 |
| 1.2.0 | 15/12/2026 | Método XAI, avaliação dos 240 casos e 720 contrastes, integridade, validação demonstrativa no Streamlit e riscos de interpretação |

A revisão documental 1.2.0 não altera o algoritmo, os parâmetros,
as características, as baselines nem a versão oficial do software.

---

CyberShield AI Community

Open Source Cybersecurity, Responsible AI,
Security Governance and Scientific Reproducibility.

Developed by Janice Lira dos Santos.

MIT License.
