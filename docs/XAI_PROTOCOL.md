# CyberShield AI — Protocolo de explicabilidade experimental (XAI)

**Versão do protocolo:** 1.0.0  
**Etapa:** 11.3 — Explainable AI & SOC Analytics (v3.5.0)  
**Data:** 14/12/2026  
**Status:** proposta metodológica anterior à implementação e aos testes de XAI.

## 1. Objetivo e escopo

Investigar a sensibilidade local da pontuação experimental do Isolation Forest
às características de um alerta já produzido pelo motor de regras. A unidade
é o alerta, não o evento bruto, ataque, incidente ou pessoa.

Este protocolo implementa o planejamento da seção 4.7 do [ROADMAP](ROADMAP.md)
e o item CS35-03. Não pretende melhorar a precisão da classificação, confirmar
ataques ou substituir a investigação do analista. Não haverá ajuste do modelo,
seleção de limiar com base no conjunto de teste ou treinamento com os rótulos
da baseline nesta etapa.

Questões de pesquisa:

- A explicação reproduz a pontuação e a decisão do modelo original?
- Qual a variação da pontuação ao substituir um bloco de características por
  uma referência sintética explícita, mantendo os demais blocos fixos?
- A explicação é estável para vetores idênticos sob condições equivalentes?
- Quais informações ausentes e limites de representação devem ser comunicados?

## 2. Referência congelada

O arquivo [src/anomaly.py](../src/anomaly.py) enviado para revisão em 14/12/2026
possui SHA-256:

```text
2cb4e39e93325b61c57257965b25fdfeff66bc6e9bc095b90c48fb00ba2d337a
```

Esse valor coincide com `reference_model_source_sha256` do relatório original
[anomaly_evaluation_v1.0.0.json](../reports/anomaly_evaluation_v1.0.0.json).
A verificação refere-se aos arquivos disponíveis para revisão, não a uma
comparação independente com a tag oficial v3.4.0.

| Configuração | Valor |
|---|---|
| Modelo | Isolation Forest |
| Treinamento | 500 vetores sintéticos |
| Gerador NumPy | default_rng(42) |
| Árvores | 100 |
| Contamination | 0,1 |
| Random state | 42 |
| Função de pontuação | decision_function |
| Classificação experimental | predict == -1 |
| Exibição | score arredondado a cinco casas decimais |

A camada de explicabilidade deverá reutilizar `alert_features` e `demo_model`,
sem modificar `src/anomaly.py`, o motor de regras, as dependências ou o
versionamento oficial nesta etapa. Não reajustar nem alterar o modelo em cache.

Preservar o dataset de avaliação, o relatório histórico, o protocolo anterior e
os resultados da execução [49357496183](https://github.com/Janice977/cybershield-ai/actions/runs/49357496183).
O relatório histórico tem SHA-256:

```text
ec09770990a1ea3d4f24624ee578fbfb97102adfad4b10e725d700c7932c6346
```

## 3. Representação e limitações

A ordem de entrada é a ordem de `FEATURE_NAMES`:

| Característica | Domínio | Interpretação |
|---|---|---|
| evidence_count | inteiro de 0 a 100 | quantidade de evidências após limitação |
| severity_high | 0 ou 1 | severidade igual a high |
| rule_auth | 0 ou 1 | CSAI-001 ou CSAI-002 |
| rule_ot | 0 ou 1 | CSAI-003 |
| rule_malware | 0 ou 1 | CSAI-004 |

Para as quatro regras conhecidas, o bloco categórico é one-hot: exatamente um
indicador igual a 1. As três colunas representam uma única variável categórica,
não três fatores independentes. CSAI-001 e CSAI-002 compartilham a categoria auth.
Horário, conteúdo das evidências, identidade, histórico e contexto operacional
não são entradas diretas do modelo. A explicação não pode inventar seu efeito.

A [avaliação anterior](ANOMALY_EVALUATION_RESULTS.md) registrou 200 casos
principais, 40 desafios, acurácia de 50%, FPR de 76%, recall de 76%, F1 de
0,6031746031746031 e ROC-AUC de 0,5184. Entre os 200 casos principais, 184
compartilham vetores com rótulos conflitantes. O teto empírico retrospectivo
para um classificador determinístico restrito àquelas cinco características
é 108/200 (54%). Esse teto é específico do conjunto e não generalizável.

Explicar o score não resolve essa insuficiência de informação e não aumenta
por si só a eficácia da classificação.

## 4. Método proposto: perturbação local por blocos

**Identificador:** `reference_block_perturbation_v1`.

Escolher antecipadamente a referência sintética `r = [2, 0, 1, 0, 0]`,
correspondente a duas evidências, severidade não alta e categoria autenticação.
O valor 2 deriva do parâmetro da Poisson, 0 da categoria de severidade mais
frequente e auth da categoria de regra mais frequente no gerador. A referência
é um vetor sintético, não um alerta típico validado nem um perfil de usuário.
Ela pode não corresponder a um alerta produzido pelo motor com seus limiares
atuais. A escolha não foi feita para maximizar métricas do conjunto de teste.

Para um vetor observado `x`, calcular `s(x) = demo_model().decision_function(x)`
com precisão integral disponível. Obter a decisão original com `predict`.
Construir três vetores de substituição, cada um a partir do vetor original:

| Bloco | Vetor hipotético |
|---|---|
| Quantidade de evidências | `[2, x1, x2, x3, x4]` |
| Severidade | `[x0, 0, x2, x3, x4]` |
| Categoria da regra | `[x0, x1, 1, 0, 0]` |

Os índices são de base zero. Substituir todo o bloco categórico de uma vez.
Não alterar os demais valores nem encadear as substituições.

Para cada bloco `g`, calcular:

```text
delta_g = s(x_substituido_g) - s(x)
```

- `delta_g > 0`: a substituição aumenta o score, tornando o vetor hipotético
  menos atípico segundo a referência do modelo.
- `delta_g < 0`: a substituição reduz o score, tornando-o mais atípico.
- `delta_g = 0` (dentro da tolerância numérica): sem variação detectável
  nesta comparação, não prova de irrelevância geral da característica.

Registrar vetor original, vetor de referência, vetor hipotético, score original,
score hipotético, diferença assinada e eventual mudança da previsão original
para a previsão hipotética. Registrar também `s(r)` como contexto da referência.
Não usar os scores arredondados para calcular diferenças ou decisões.

A ordem dos blocos será fixa. Se houver ordenação visual por magnitude,
utilizar `abs(delta_g)` e desempate pela ordem original dos blocos. A magnitude
é sensibilidade a esta substituição particular, não importância universal.

## 5. Validade das perturbações e incerteza

Validar domínios numéricos, finitude e one-hot antes de pontuar. Uma combinação
válida no espaço de features pode não ser produzível pelo motor de regras.
Não fabricar eventos ou alertas para justificar os vetores hipotéticos.
Rotular todas as substituições como intervenções matemáticas, não eventos
observados nem ações que um operador deva executar.

Registrar se cada vetor hipotético coincide exatamente com algum dos 500
vetores de referência reconstruídos a partir do gerador original. A ausência
de coincidência indica falta de suporte exato nessa amostra discreta, não
impossibilidade matemática. Não descartar resultados silenciosamente.
A presença de coincidência tampouco demonstra plausibilidade operacional.
Não reconstruir a distribuição a partir dos rótulos de avaliação.

Se faltar informação necessária (ID, regra conhecida, severidade ou contagem
válida), retornar estado explícito de explicação indisponível. Não transformar
ausência em zero silenciosamente na camada XAI. A entrada do explicador deve
ser validada antes de chamar o extrator existente, inclusive rejeitando booleanos
como contagens, números não inteiros, contagens negativas e categorias desconhecidas.
Contagens inteiras superiores a 100 devem ter sua limitação declarada.
Não alterar a política de pontuação do modelo original para acomodar a XAI.

Quando a telemetria contextual não estiver disponível, registrar que o modelo
não avalia esse contexto; não inventar confiança ou probabilidade. Um score
próximo de zero sinaliza proximidade do limiar matemático, não incerteza
probabilística calibrada. Não aplicar um novo limiar de classificação.

## 6. Interpretação responsável

O método é uma análise de sensibilidade local dependente da referência escolhida.
Não é SHAP, não é LIME, não representa atribuição causal nem decomposição aditiva
exata da pontuação. Interações entre blocos podem existir. A soma das diferenças
não precisa coincidir com a diferença entre `s(r)` e `s(x)`.

Uma mudança de classificação hipotética não constitui recomendação para alterar
severidade, evidências, regra ou registros reais. Um resultado negativo não
confirma ataque; um resultado não negativo não comprova ausência de ataque.
Não elevar ou reduzir automaticamente a prioridade operacional com base na XAI.

Separar explicitamente:

1. Fatos observados e características derivadas do alerta.
2. Hipótese produzida pela regra de detecção.
3. Score e classificação experimental do Isolation Forest.
4. Contrastes hipotéticos do explicador.
5. Limitações e orientação de revisão humana.

A explicação deve permanecer defensiva, educacional e complementar à triagem.
Não produzir porcentagens de confiança, probabilidade de comprometimento,
conclusão sobre pessoas ou afirmações de causalidade.

## 7. Contrato de saída proposto

Implementar inicialmente um módulo separado `src/explainability.py`.
O contrato será confirmado na implementação e versionado. Campos mínimos:

| Campo | Finalidade |
|---|---|
| schema_version | versão do esquema da explicação |
| method | identificador do método |
| alert_id | identificador estável proveniente do alerta |
| status | available ou unavailable |
| reason | motivo explícito de indisponibilidade, quando aplicável |
| features | características efetivamente pontuadas |
| reference_features | vetor de referência explícito |
| decision_score | score original não arredondado |
| demo_anomaly | classificação original via predict |
| reference_score | score da referência |
| contrasts | três contrastes com valores, diferenças e decisões |
| limitations | avisos de escopo, suporte e ausência de contexto |
| human_review_required | orientação de revisão humana |

Os campos numéricos indisponíveis devem ser `null` ou omitidos conforme o
esquema documentado, nunca substituídos por resultados fictícios. A orientação
de revisão humana não implica que exista um mecanismo automático de aprovação.
Não incluir entidade, IP, nome de usuário, evento bruto ou conteúdo de logs
na saída própria da XAI. O identificador estável também requer proteção quando
associável a dados pessoais; não equivale a anonimização.

## 8. Plano de testes e critérios de aceitação

Os critérios abaixo são prospectivos. Nenhum teste de XAI foi executado por
este documento. Utilizar Python 3.11 e 3.12 na CI.

| ID | Verificação | Critério |
|---|---|---|
| XAI-01 | Coerência com modelo original | Score integral coincide em tolerância absoluta de 1e-12; previsão coincide exatamente |
| XAI-02 | Coerência dos contrastes | Delta calculado corretamente para cada bloco, tolerância absoluta de 1e-12 |
| XAI-03 | Domínio | Todos os vetores válidos, categoria one-hot preservada |
| XAI-04 | Blocos | Somente o bloco selecionado varia em cada contraste |
| XAI-05 | Identidade | Referência igual ao bloco original gera delta zero dentro da tolerância |
| XAI-06 | Estabilidade | Vetores idênticos geram os mesmos resultados numéricos sob condições equivalentes |
| XAI-07 | Entradas inválidas | Indisponibilidade explícita sem dados fabricados |
| XAI-08 | Limitação de contagem | Valores acima de 100 identificados; vetor coincide com extrator |
| XAI-09 | Privacidade | Nenhum campo bruto de entidade ou log na saída própria |
| XAI-10 | Não regressão | Scores, previsões e hashes de referência preservados no mesmo ambiente |
| XAI-11 | Serialização | JSON válido, sem NaN/Infinity e com esquema versionado |
| XAI-12 | Comunicação | Sem alegações de causalidade, probabilidade ou confirmação de ataque |

Testar casos de todas as regras conhecidas, fronteiras de contagem, severidade,
vetores coincidentes, referência idêntica e dados faltantes. Para XAI-10,
comparar os resultados antes e depois da chamada ao explicador na mesma
instância e ambiente; não exigir igualdade binária entre versões distintas de
bibliotecas sem experimento específico. Conferir que arquivos históricos não
foram sobrescritos. Os testes com modelo simulado devem ser identificados como
unitários; incluir testes de integração com o modelo real.

## 9. Avaliação experimental da camada XAI

O conjunto histórico poderá servir para diagnóstico e regressão, não para
alegar generalização nem selecionar parâmetros do modelo. Não utilizar
`expected_anomaly` ou `scenario_family` como entrada da explicação.

Medir cobertura de explicações disponíveis, contagem de indisponibilidades
por motivo, consistência com o score original, validade das perturbações,
frequência de coincidência com suporte sintético e estabilidade numérica.
Distinguir denominadores, casos principais e desafios. Documentar eventuais
falhas; não inventar métricas quando não calculadas. A avaliação de utilidade
para analistas exigirá estudo próprio, não se presume a partir desses testes.

Registrar versão do método, hash do código do modelo, commit, versão das
bibliotecas, referência e parâmetros. Preservar resultados desfavoráveis.
Salvar novos relatórios em caminhos distintos da baseline congelada.

## 10. Integração e sequência de implementação

- 11.3.1 — Revisão do código original e protocolo de XAI.
- 11.3.2 — Implementação do módulo separado.
- 11.3.3 — Testes unitários e de integração.
- 11.3.4 — Avaliação experimental de coerência, estabilidade e limitações.
- 11.3.5 — Integração controlada na interface Streamlit.
- 11.3.6 — Documentação e revisão de governança.

Cada entrega passa por Pull Request e pelos controles automatizados existentes.
A interface deverá distinguir a explicação hipotética das evidências reais,
mostrar indisponibilidade sem falsa certeza e preservar a política de upload
público restrito a dados sintéticos. Não adicionar APIs externas, dependências
extras de XAI ou ações autônomas nesta etapa. As exportações serão tratadas no
escopo correspondente do roadmap, com compatibilidade e minimização.

A versão oficial permanece v3.4.0 até a preparação e validação do lançamento.
A aprovação da documentação não equivale à implementação nem à eficácia da XAI.

## 11. Referências internas

- [Roadmap](ROADMAP.md), seção 4.7.
- [Model Card](MODEL_CARD.md).
- [Protocolo de avaliação do Isolation Forest](ANOMALY_EVALUATION_PROTOCOL.md).
- [Resultados da avaliação experimental](ANOMALY_EVALUATION_RESULTS.md).
- [Política de IA responsável](RESPONSIBLE_AI_POLICY.md).
- [Matriz de riscos](RISK_MATRIX.md).

---

CyberShield AI Community — Intelligent Defense. Responsible AI. Trusted Governance.
