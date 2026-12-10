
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
| Versão do Model Card | 1.0.0 |
| Data | 10/12/2026 |
| Estado | Experimental e educacional |
| Licença do projeto | MIT |
| Release de destino | v3.4.0 |

## 2. Finalidade

O modelo Isolation Forest integra a camada experimental
de inteligência artificial do CyberShield AI.

Sua finalidade é atribuir pontuações de anomalia aos
alertas previamente produzidos pelo motor de regras,
considerando uma distribuição sintética de referência.

O modelo constitui um recurso complementar de análise
e exploração de anomalias.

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
9. Revisão humana, conforme a política de uso.

O modelo não executa ações de resposta automatizada.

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

O modelo não possui, nesta etapa, validação independente
em conjuntos de dados operacionais representativos.

| Indicador | Situação |
|---|---|
| Accuracy | Não avaliado |
| Precision | Não avaliado |
| Recall | Não avaliado |
| F1-Score | Não avaliado |
| Taxa de falsos positivos | Não avaliado |
| Taxa de falsos negativos | Não avaliado |
| Robustez operacional | Não avaliado |
| Calibração de probabilidades | Não aplicável |

A avaliação científica v1.0.0 do CyberShield AI
refere-se exclusivamente ao motor de regras.

Os resultados de 50% apresentados naquela avaliação
não podem ser atribuídos ao Isolation Forest.

Referência:

[Scientific Detection Evaluation](EVALUATION.md)

Uma avaliação específica do modelo de IA deverá ser
desenvolvida separadamente.

## 12. Transparência e explicabilidade

A implementação disponibiliza as características
utilizadas na geração da pontuação.

Também disponibiliza:

- Identificação da regra associada.
- Pontuação experimental.
- Indicador de anomalia.
- Aviso explícito sobre limitações.
- Registro da execução na trilha de processamento.

A exposição das features permite inspecionar as
informações fornecidas ao modelo.

Entretanto, não constitui uma explicação causal
ou uma atribuição individual da contribuição
de cada feature para a pontuação.

Métodos adicionais de explicabilidade permanecem
como oportunidade de desenvolvimento futuro.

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
- Possibilidade de falsos positivos e falsos negativos.
- Ausência de detecção de eventos que não geraram alertas.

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

Os riscos devem ser considerados antes de qualquer
ampliação da finalidade experimental.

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

Melhorias planejadas ou recomendadas:

- Dataset independente de avaliação do modelo.
- Testes específicos de qualidade das features.
- Avaliação de falsos positivos e falsos negativos.
- Avaliação de sensibilidade dos parâmetros.
- Análise de robustez.
- Métodos adicionais de explicabilidade.
- Monitoramento de mudanças nas distribuições.
- Avaliação de privacidade.
- Registro de versões e parâmetros experimentais.
- Revisão por especialistas.
- Documentação dos resultados experimentais.
- Avaliação de impacto antes de ampliar a finalidade.

Essas melhorias não devem ser interpretadas como
funcionalidades já implementadas.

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

A evolução do componente deverá ser acompanhada
por avaliação científica independente e práticas
de governança responsável de inteligência artificial.

---

CyberShield AI Community

Open Source Cybersecurity, Responsible AI,
Security Governance and Scientific Reproducibility.

Developed by Janice Lira dos Santos.

MIT License.
