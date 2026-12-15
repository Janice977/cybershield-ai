
# CyberShield AI — Responsible AI Policy

## 1. Identificação

| Informação | Descrição |
|---|---|
| Projeto | CyberShield AI Community |
| Autora | Janice Lira dos Santos |
| Documento | Política de Inteligência Artificial Responsável |
| Versão | 1.1.0 |
| Data da revisão | 15/12/2026 |
| Primeira edição | 10/12/2026 |
| Release oficial vigente | v3.4.0 |
| Revisão documental de destino | v3.5.0 (em desenvolvimento) |
| Estado | Experimental e educacional |
| Classificação | Público |
| Responsabilidade | Manutenção do projeto |

## 2. Objetivo

Estabelecer princípios, diretrizes e responsabilidades
para o desenvolvimento e a utilização responsável
da inteligência artificial no CyberShield AI.

Esta política busca promover:

- Ética e responsabilidade.
- Transparência e explicabilidade.
- Segurança e robustez.
- Privacidade e proteção de dados.
- Supervisão humana.
- Rastreabilidade.
- Gestão de riscos.
- Melhoria contínua.

O projeto possui finalidade defensiva, experimental,
educacional e colaborativa.

Esta política não constitui certificação, auditoria
independente ou declaração de conformidade regulatória.

## 3. Escopo

Esta política aplica-se às atividades de desenvolvimento,
avaliação, documentação e utilização dos componentes
de inteligência artificial do CyberShield AI.

Abrange:

- Modelo experimental Isolation Forest.
- Geração de dados sintéticos.
- Extração de características.
- Pontuação de anomalias.
- Explicabilidade local por contrastes hipotéticos (XAI).
- Avaliação experimental de IA e XAI, incluindo a interface demonstrativa.
- Processamento de alertas.
- Relatórios e resultados experimentais.
- Integrações futuras de inteligência artificial.
- Contribuições relacionadas aos componentes de IA.

## 4. Princípios fundamentais

### 4.1 Ética e responsabilidade

A inteligência artificial deverá ser desenvolvida
para finalidades legítimas, defensivas e educacionais.

O desenvolvimento deverá considerar possíveis impactos
sobre pessoas, organizações, dados e infraestruturas.

### 4.2 Transparência

As funcionalidades, limitações, parâmetros e resultados
experimentais deverão ser documentados.

Não deverão ser apresentadas capacidades não implementadas
ou resultados que não tenham sido efetivamente avaliados.

### 4.3 Explicabilidade

Os usuários deverão receber informações suficientes
para compreender a natureza experimental dos resultados.

A exposição das características utilizadas pelo modelo
não equivale a uma explicação causal completa.

A explicação local deverá informar o método, a referência,
os blocos alterados, o sentido dos deltas, o suporte sintético,
a classificação original e as limitações da representação.

Não deverá apresentar contraste hipotético como causa de um
incidente, importância causal ou recomendação de resposta.
A ausência de explicação ou de suporte deverá ser comunicada
explicitamente, sem valores inventados ou confiança artificial.

### 4.4 Supervisão humana

Resultados de inteligência artificial deverão ser
interpretados mediante análise humana e contextual.

A responsabilidade pelas decisões não deverá ser
transferida exclusivamente ao modelo.

### 4.5 Privacidade

A utilização de dados deverá observar finalidade,
necessidade, minimização, segurança e autorização adequada.

### 4.6 Segurança e robustez

Os componentes de inteligência artificial deverão
ser submetidos a controles proporcionais aos riscos
identificados.

### 4.7 Equidade e prevenção de vieses

Distribuições artificiais, escolhas de características
e parâmetros podem introduzir vieses nos resultados.

Possíveis distorções deverão ser identificadas,
documentadas e avaliadas.

Não se presume ausência de viés apenas porque
os dados de treinamento são sintéticos.

A avaliação de colisões entre vetores e de diferenças de
comportamento por regra deverá orientar a investigação de vieses.
Essas análises não constituem auditoria de equidade demográfica;
não há validação de equidade em populações reais.

### 4.8 Prestação de contas

Alterações relevantes, resultados experimentais
e decisões de governança deverão ser registradas
e disponibilizadas para revisão.

## 5. Finalidades permitidas pela política

O CyberShield AI destina-se a:

- Educação em segurança cibernética.
- Pesquisa exploratória.
- Desenvolvimento de software defensivo.
- Laboratórios de segurança da informação.
- Avaliação experimental de alertas.
- Investigação de técnicas de detecção de anomalias.
- Demonstrações controladas.
- Desenvolvimento colaborativo de inteligência artificial.

A utilização deverá respeitar a legislação aplicável
e os direitos de terceiros.

## 6. Usos incompatíveis com a finalidade

O projeto não deverá ser utilizado como:

- Ferramenta de ataque cibernético.
- Sistema de vigilância abusiva.
- Mecanismo de discriminação.
- Sistema autônomo de punição de usuários.
- Ferramenta de bloqueio automatizado sem revisão.
- Sistema de controle autônomo de equipamentos industriais.
- Mecanismo exclusivo de confirmação de incidentes.
- Substituto de profissionais de segurança.
- Solução validada para operações críticas de produção.
- Mecanismo de reclassificação, descarte ou escalonamento automático
  de alertas com base exclusiva em scores ou contrastes de XAI.
- Instrumento de atribuição de culpa, intenção ou causalidade a pessoas
  com base em características e pontuações experimentais.

Essas diretrizes representam a política de uso responsável
do projeto e não alteram os termos da licença MIT.

## 7. Governança do Isolation Forest

O modelo atual utiliza:

| Componente | Configuração |
|---|---|
| Algoritmo | Isolation Forest |
| Aprendizagem | Não supervisionada |
| Amostras de referência | 500 vetores sintéticos |
| Número de árvores | 100 |
| Características | 5 |
| Contamination | 0.1 |
| Random state | 42 |
| Estado | Experimental |

O modelo atua exclusivamente sobre alertas
previamente gerados pelo motor de regras.

Sua pontuação representa uma medida experimental
de anomalia em relação à distribuição de referência.

A pontuação não representa:

- Probabilidade de ataque.
- Confirmação de comprometimento.
- Medida calibrada de risco.
- Evidência conclusiva de atividade maliciosa.

Detalhes técnicos:

[Model Card](MODEL_CARD.md)

### 7.1. Governança da explicabilidade local (XAI)

O método `reference_block_perturbation_v1` foi integrado na etapa 11.3.
Ele utiliza a mesma referência experimental do Isolation Forest,
sem reajustar o modelo. A referência fixa de explicação é
`[2, 0, 1, 0, 0]`, na ordem das cinco características do Model Card.

Cada contraste substitui um bloco do vetor original pela referência,
mantendo os demais inalterados:

| Bloco | Substituição hipotética |
|---|---|
| `evidence_count` | Contagem igual a 2 |
| `severity_high` | Indicador igual a 0 |
| `rule_category` | Bloco categórico one-hot igual a `[1, 0, 0]` |

`delta = score_hipotetico - score_original`.

Delta positivo indica menor atipicidade segundo o modelo;
negativo indica maior atipicidade. Valores absolutos até `1e-12`
são tratados como sem mudança detectável nesta comparação.
A decisão utiliza `predict`, não a pontuação arredondada.

Os contrastes são independentes no procedimento de substituição,
não cumulativos e não necessariamente independentes estatisticamente.
O método não é SHAP, LIME, explicação causal ou decomposição aditiva.
Os deltas não deverão ser somados, convertidos em percentuais de
importância ou usados para alterar a evidência original.

### 7.2. Suporte sintético e indisponibilidade

Suporte exato significa coincidência do vetor com pelo menos um
dos 500 vetores reconstruídos do gerador sintético original.
Não é probabilidade, confiança calibrada ou validação de
plausibilidade operacional. Ausência de suporte exige cautela,
mas não invalida automaticamente um contraste matematicamente válido.

Entradas inválidas devem resultar em indisponibilidade explícita,
com motivo, scores nulos e sem contrastes fictícios. Falhas de cálculo
não devem ser apresentadas como explicações bem-sucedidas.
A triagem e a classificação originais devem ser preservadas.

A proximidade do limiar e a mudança de classificação hipotética
não representam uma estimativa calibrada de incerteza.

Referências: [Protocolo XAI](XAI_PROTOCOL.md),
[Model Card](MODEL_CARD.md) e [Resultados de XAI](XAI_EVALUATION_RESULTS.md).

## 8. Governança de dados

### 8.1 Dados sintéticos

A referência de treinamento do modelo atual
é gerada exclusivamente a partir de dados sintéticos.

As distribuições artificiais deverão ser documentadas.

### 8.2 Dados autorizados

Dados reais, quando utilizados em ambientes locais,
deverão possuir finalidade legítima e autorização adequada.

A autorização de acesso não substitui a avaliação
da base legal aplicável ao tratamento de dados pessoais.

### 8.3 Minimização

Deverão ser utilizadas somente as informações
necessárias à finalidade da análise.

### 8.4 Dados pessoais

Identificadores de entidades podem estar presentes
nos alertas e relatórios exportados.

A ausência de dados pessoais no treinamento
não garante ausência de dados pessoais nas saídas.

Deverão ser considerados:

- Controle de acesso.
- Minimização.
- Pseudonimização ou anonimização, quando aplicável.
- Retenção adequada.
- Descarte seguro.
- Proteção contra divulgação indevida.

A saída específica do explicador não deverá incluir entidades,
IPs, usuários, eventos brutos ou conteúdo de logs. Identificadores
estáveis de alertas podem permitir associação com registros originais;
não constituem anonimização. A proteção deverá abranger essa associação,
os logs, a interface e os relatórios existentes.

Verificações estruturais de campos proibidos são controles limitados;
não substituem a avaliação integral dos fluxos de dados, das bases legais,
da retenção, do acesso e dos riscos de reidentificação.

### 8.5 Demonstração pública

A demonstração pública deverá permanecer restrita
a dados sintéticos e funcionalidades controladas.

Dados pessoais, credenciais e registros confidenciais
não deverão ser publicados no repositório.

Na interface pública, a entrada por upload deverá permanecer desativada.
O painel XAI é apresentado sob demanda e utiliza a demonstração sintética.
Não deverão ser adicionados conectores externos ou exportações contendo
informações sensíveis sem avaliação prévia de segurança e privacidade.
A explicação permanece separada dos relatórios e da trilha existentes
nesta etapa; não há novo exportador XAI no painel.

## 9. Proteção de dados e privacidade

O desenvolvimento deverá considerar os princípios
de proteção de dados pessoais e privacidade desde
a concepção do sistema.

A Lei Geral de Proteção de Dados Pessoais
(Lei nº 13.709/2018) deverá ser observada
quando aplicável ao tratamento realizado.

A conformidade depende do contexto, da finalidade,
das responsabilidades e das medidas efetivamente adotadas.

Esta política não representa certificação de conformidade
com a LGPD.

## 10. Supervisão humana

Antes de utilizar uma sinalização experimental
como parte de uma decisão, o analista deverá:

1. Identificar o alerta original.
2. Examinar as evidências disponíveis.
3. Verificar a qualidade da telemetria.
4. Considerar o contexto operacional.
5. Avaliar as limitações do modelo.
6. Realizar investigação complementar, quando necessária.
7. Registrar a justificativa da decisão.

Nenhuma pontuação experimental deverá justificar,
isoladamente, ações de bloqueio, punição ou intervenção.

A supervisão humana é um requisito de governança.

O módulo atual não implementa um mecanismo técnico
obrigatório de aprovação humana.

### 10.1. Revisão de resultados XAI

Antes de considerar uma explicação, o analista deverá conferir
sua associação ao alerta, a referência, o suporte, a classificação
original e o significado de cada contraste. Ausência de suporte,
explicação indisponível, divergência de valores ou gráfico incompleto
deverá motivar revisão, sem preenchimento de resultados por suposição.

Nenhum alerta deverá ser descartado, escalado, reclassificado ou
tratado automaticamente apenas por score, suporte ou delta de XAI.
Uma alteração hipotética não modifica a severidade, as evidências
ou a decisão original. O registro da análise deverá distinguir
observações, hipóteses, evidências e justificativa humana, minimizando
identificadores e protegendo registros conforme o contexto.

O painel não implementa uma etapa obrigatória de aprovação humana;
a supervisão permanece um requisito de processo e governança.

## 11. Transparência e comunicação

Resultados, documentação e comunicações públicas
deverão distinguir claramente:

- Funcionalidades implementadas.
- Funcionalidades experimentais.
- Recursos planejados.
- Resultados efetivamente medidos.
- Hipóteses ainda não verificadas.
- Limitações conhecidas.

É inadequado apresentar resultados sintéticos
como comprovação de desempenho operacional.

A documentação deverá informar quando uma avaliação
não tiver sido realizada.

### 11.1. Comunicação de XAI na interface e em publicações

A interface e a documentação deverão apresentar o caráter experimental,
a natureza não causal e não aditiva dos contrastes, o suporte sintético
e as limitações junto aos resultados. A escala e o arredondamento do
gráfico deverão permitir interpretação coerente com a tabela.

Não deverão ser usados termos como precisão de detecção de 100%,
risco zero, explicabilidade causal comprovada ou validação operacional
com base nos indicadores de cobertura e consistência de XAI.
A publicação deverá explicitar o denominador e o escopo de cada métrica.

## 12. Avaliação científica

A avaliação científica deverá observar:

- Definição explícita dos objetivos.
- Identificação das versões avaliadas.
- Documentação dos dados utilizados.
- Registro dos parâmetros.
- Preservação dos resultados.
- Reprodutibilidade.
- Comunicação das limitações.
- Reconhecimento de resultados desfavoráveis.

### 12.1. Separação das avaliações

A baseline histórica v1.0.0 do motor de regras avalia cenários
sintéticos de detecção. Seus indicadores de 50% não representam
o desempenho do Isolation Forest.

A baseline específica v1.0.0 do Isolation Forest, concluída em
14/12/2026, avaliou 200 casos principais rotulados por contexto e
40 desafios sem rótulo conclusivo. Nos casos principais, foram
observados accuracy de 50%, precision de 50%, recall de 76%,
F1 de 60,3175%, FPR de 76%, FNR de 24% e ROC-AUC de 0,5184.

Os conflitos de rótulos contextuais em vetores idênticos alcançaram
184/200 casos (92%); o máximo retrospectivo de acertos para um
classificador determinístico restrito às cinco características foi
108/200 (54%), neste conjunto. Os desafios não integram as métricas
rotuladas. Esses achados não estimam desempenho operacional.

### 12.2. Evidências da avaliação experimental de XAI

A avaliação diagnóstica de XAI v1.0.0 reutilizou os 240 casos
congelados, sem reajuste de modelo, regras ou referência.

| Indicador | Resultado observado |
|---|---:|
| Explicações disponíveis | 240/240 (100%) |
| Contrastes válidos | 720/720 (100%) |
| Scores históricos correspondentes (tolerância absoluta 1e-12) | 240/240 |
| Classificações históricas correspondentes | 240/240 |
| Vetores observados com suporte exato | 212/240 (88,33%) |
| Contrastes com suporte exato | 678/720 (94,17%) |
| Contrastes sem suporte exato | 42/720 (5,83%) |
| Mudanças hipotéticas de classificação | 324/720 (45%) |
| Deltas sem mudança detectável | 150/720 (20,83%) |
| Falhas registradas nas verificações | 0 |

Os 42 contrastes sem suporte pertencem à CSAI-002. A cobertura de
explicações e a fidelidade ao score histórico não demonstram eficácia
na detecção de ataques, utilidade para analistas, robustez operacional
ou redução de falsos positivos. Os resultados anteriores de desempenho
do Isolation Forest permanecem inalterados.

### 12.3. Integridade e reprodutibilidade

Os resultados históricos devem ser preservados em arquivos versionados,
com identificação do código, dados, parâmetros, dependências, ambiente
e hashes SHA-256. O hash permite verificar integridade em relação à
referência registrada; não é assinatura digital ou auditoria externa.

A documentação de XAI registra duas execuções do workflow dedicado,
com relatórios repetidos byte a byte dentro de cada execução e resultados
científicos iguais entre os dois ambientes observados, apesar da diferença
no metadado de plataforma. Isso não comprova equivalência universal.

Novos experimentos devem usar caminhos de saída inéditos, sem sobrescrever
as baselines. Alterações de critérios, referência ou modelo deverão ser
versionadas e avaliadas em conjunto independente, separado do ajuste e
definido previamente. Resultados negativos deverão ser preservados.

### 12.4. Alcance da validação demonstrativa

O PR #40 integrou o painel XAI ao Streamlit. As capturas da demonstração
pública de 15/12/2026 sustentam correspondência numérica de quatro scores
e 12 contrastes com a baseline, na precisão exibida. O Model Card registra
que a escala do gráfico CSAI-002 ainda requer nova evidência visual
específica; downloads, restrição de upload e ocultação do painel foram
confirmados por relato geral da usuária, sem teste independente adicional.

A validação demonstrativa não substitui testes ampliados de interface,
acessibilidade, segurança, carga, privacidade ou compreensão por analistas.
Uma avaliação independente e representativa do componente de IA
permanece necessária antes de qualquer ampliação de finalidade.

Referências:

- [Scientific Evaluation](EVALUATION.md)
- [Protocolo de avaliação da IA](ANOMALY_EVALUATION_PROTOCOL.md)
- [Resultados experimentais da IA](ANOMALY_EVALUATION_RESULTS.md)
- [Baseline histórica da IA](../reports/anomaly_evaluation_v1.0.0.json)
- [Protocolo XAI](XAI_PROTOCOL.md)
- [Resultados experimentais de XAI](XAI_EVALUATION_RESULTS.md)
- [Baseline histórica XAI](../reports/xai_evaluation_v1.0.0.json)

## 13. Gestão de riscos de inteligência artificial

A gestão de riscos deverá considerar:

- Falsos positivos e falsos negativos.
- Interpretação inadequada das pontuações.
- Vieses decorrentes de dados sintéticos.
- Alterações nas distribuições dos dados.
- Exposição de informações pessoais.
- Automação excessiva.
- Dependência da qualidade da telemetria.
- Uso fora da finalidade experimental.
- Vulnerabilidades na cadeia de suprimentos.
- Inferências causais indevidas e confiança excessiva no suporte sintético.
- Colisões de representação e uso de contrastes em decisões operacionais.
- Exposição indireta de dados, interpretação gráfica incorreta e
  comunicação inadequada de explicações indisponíveis.
- Ajuste retrospectivo, perda ou sobrescrita de baselines.

Os riscos deverão ser avaliados e tratados
proporcionalmente à sua criticidade.

Referência:

[Risk Management Matrix](RISK_MATRIX.md)

Os riscos residuais ainda deverão ser avaliados
com base em evidências da eficácia dos controles.

A matriz v1.1.0 registra 29 riscos inerentes e 29 controles,
incluindo R-21 a R-29 e C-21 a C-29 associados à XAI e à avaliação.
Os níveis são estimativas qualitativas, não frequências de incidentes.
Riscos críticos requerem evitar ou suspender a atividade afetada
até avaliação adequada; a demonstração não autoriza uso operacional.

A política corresponde ao controle C-18 como requisito documental;
a integração desta revisão não comprova eficácia do controle nem
aceitação de riscos residuais. Os riscos residuais permanecem pendentes
até avaliação fundamentada e decisão registrada pela manutenção.

## 14. Segurança e DevSecOps

O projeto adota controles complementares:

| Controle | Situação |
|---|---|
| Testes automatizados com Pytest | Implementado |
| Auditoria de dependências com Pip-audit | Implementado |
| Análise estática com Bandit | Implementado |
| Permissões de leitura nos workflows | Implementado |
| Persistência de credenciais desabilitada | Implementado |
| Controle de versão e pull requests | Adotado |
| Avaliação científica automatizada das regras | Implementado |
| Registro de integridade do dataset | Implementado |
| Model Card | Documentado |
| Matriz de riscos | Documentada |
| Supervisão humana | Requisito de governança |
| Avaliação experimental do Isolation Forest | Implementada e documentada |
| Protocolo, explicador, avaliador e testes XAI | Implementados ou documentados conforme sua natureza |
| Workflow e baseline XAI | Implementado e documentada |
| Painel XAI sob demanda | Implementado (PR #40) |
| Verificação de não regressão experimental | Implementada no avaliador |
| Minimização estrutural da saída XAI | Implementada no escopo do explicador e avaliador |
| Validação ampliada da interface e utilidade para analistas | Parcial na interface; utilidade não avaliada |
| Avaliação independente da IA | Pendente |
| Monitoramento de model drift | Planejado |

A aprovação dos controles automatizados não garante
ausência absoluta de vulnerabilidades nem comprova
a eficácia operacional do modelo.

## 15. Gestão de incidentes relacionados à IA

Possíveis comportamentos inadequados, resultados
inesperados ou riscos associados à inteligência
artificial deverão ser analisados.

O tratamento recomendado contempla:

1. Identificação do comportamento observado.
2. Registro das versões e condições de execução.
3. Preservação segura das evidências.
4. Avaliação do impacto.
5. Restrição da funcionalidade, quando necessária.
6. Investigação da causa.
7. Planejamento de medidas corretivas.
8. Validação das alterações.
9. Atualização da documentação e dos riscos.

Informações sensíveis não deverão ser divulgadas
em canais públicos.

Vulnerabilidades deverão ser comunicadas conforme:

[Security Policy](../SECURITY.md)

Comportamentos que exigem revisão incluem divergência entre score e
classificação, associação incorreta ao alerta, explicação fabricada,
exposição de informações, interpretação gráfica enganosa e alteração
indevida de baseline. A ausência de suporte sintético, por si só,
não constitui vulnerabilidade nem incidente confirmado.

Quando houver dúvida sobre a integridade da explicação, deverá ser
priorizada a preservação do alerta original e a restrição da função
afetada, conforme o impacto. Evidências sensíveis deverão permanecer
em canais autorizados.

## 16. Responsabilidades

### Manutenção do projeto

- Coordenar a governança de IA.
- Revisar alterações relevantes.
- Priorizar o tratamento de riscos.
- Manter a documentação atualizada.
- Registrar decisões e limitações.
- Promover desenvolvimento responsável.
- Manter coerência entre a política, o Model Card, a matriz de riscos
  e os protocolos; registrar pendências e decisões de aceitação.

### Colaboradores

- Respeitar a finalidade defensiva do projeto.
- Documentar contribuições.
- Comunicar problemas e riscos identificados.
- Não publicar dados confidenciais.
- Evitar alegações de desempenho sem evidências.
- Preservar baselines e documentar mudanças de método, referência ou saída.

### Usuários

- Respeitar as limitações do sistema.
- Utilizar dados sintéticos ou autorizados.
- Interpretar resultados com cautela.
- Manter supervisão humana.
- Comunicar comportamentos inesperados.
- Não utilizar deltas ou suporte sintético como justificativa exclusiva
  de decisões operacionais.

As responsabilidades são proporcionais à estrutura
atual de um projeto open source.

Não pressupõem a existência de equipes formais
ou responsáveis externos já designados.

## 17. Gestão de mudanças

Alterações relevantes nos componentes de IA deverão
ser acompanhadas de:

- Descrição da mudança.
- Justificativa técnica.
- Avaliação dos riscos.
- Revisão das características de entrada.
- Testes aplicáveis.
- Atualização do Model Card.
- Atualização da documentação.
- Registro dos resultados e limitações.

Mudanças de finalidade, uso de dados reais
para treinamento ou introdução de novos modelos
exigirão avaliação específica antes da adoção.

Mudanças na XAI deverão incluir avaliação de domínio das features,
referência, suporte, estados indisponíveis, não mutação do alerta,
privacidade, arredondamento, apresentação gráfica e compatibilidade
do esquema de saída. A documentação deverá identificar a versão do
método e os efeitos sobre a comparabilidade histórica.

Os checks de integração contínua devem ser revisados antes e após
a integração, sem confundir aprovação técnica com aprovação de riscos
ou validação científica independente.

## 18. Critérios para evolução do modelo

Antes de considerar uma ampliação da finalidade,
deverão ser avaliados:

- Desempenho em dados independentes.
- Robustez.
- Qualidade e representatividade dos dados.
- Privacidade e proteção de dados.
- Riscos residuais.
- Explicabilidade.
- Monitoramento.
- Segurança.
- Capacidade de supervisão humana.

Enquanto essas condições não forem adequadamente
avaliadas, o modelo deverá permanecer experimental.

A cobertura experimental de XAI não substitui os critérios acima.
A avaliação futura deverá considerar estabilidade, compreensão por
analistas, qualidade contextual das features, ausência de extrapolação
indevida, efeitos de mudanças de dependências e novos conjuntos de teste
independentes. A finalidade experimental não será ampliada apenas
pela implementação de uma camada de explicabilidade.

## 19. Monitoramento e melhoria contínua

Indicadores e evidências recomendados:

| Indicador | Fonte |
|---|---|
| Resultados dos testes | GitHub Actions |
| Ocorrências SAST | Bandit |
| Vulnerabilidades em dependências | Pip-audit |
| Resultados científicos das regras | Relatório de avaliação |
| Riscos identificados | Matriz de riscos |
| Alterações do modelo | Model Card |
| Problemas relatados | Issues e registros autorizados |
| Resultados contextuais do Isolation Forest | Baseline específica da IA |
| Cobertura, fidelidade e contrastes válidos XAI | Relatório XAI versionado |
| Suporte exato por regra e por bloco | Relatório XAI versionado |
| Explicações indisponíveis e falhas | Testes e registros autorizados |
| Coerência da interface, escalas e avisos | Evidências de validação funcional; ampliação pendente |
| Integridade e repetibilidade | Hashes, manifestos e workflows dedicados |
| Riscos residuais e decisões de tratamento | Matriz de riscos; avaliação pendente |
| Compreensão e utilidade por analistas | Avaliação futura |
| Desempenho independente da IA | Avaliação futura |
| Mudanças de distribuição | Monitoramento futuro |

Indicadores planejados não deverão ser apresentados
como controles já implementados.

## 20. Revisão da política

Esta política deverá ser revisada:

- Antes de releases relevantes.
- Quando houver alteração do modelo, do método XAI ou de sua referência.
- Após novas avaliações científicas ou identificação de limitações de interface.
- Quando novas fontes de dados forem introduzidas.
- Quando surgirem novos riscos.
- Após incidentes relevantes.
- Quando houver mudanças significativas na finalidade.
- Quando novos requisitos aplicáveis forem identificados.

Recomenda-se revisão periódica trimestral.

A revisão deverá registrar a versão, a data
e as principais alterações realizadas.

## 21. Documentos relacionados

- [Model Card](MODEL_CARD.md)
- [Risk Management Matrix](RISK_MATRIX.md)
- [Scientific Evaluation](EVALUATION.md)
- [Protocolo de avaliação da IA](ANOMALY_EVALUATION_PROTOCOL.md)
- [Resultados experimentais da IA](ANOMALY_EVALUATION_RESULTS.md)
- [Protocolo XAI](XAI_PROTOCOL.md)
- [Resultados experimentais de XAI](XAI_EVALUATION_RESULTS.md)
- [Baseline XAI](../reports/xai_evaluation_v1.0.0.json)
- [Roadmap](ROADMAP.md)
- [Master Plan](../MASTER_PLAN.md)
- [Security Policy](../SECURITY.md)
- [Code of Conduct](../CODE_OF_CONDUCT.md)
- [Contributing Guidelines](../CONTRIBUTING.md)

## 22. Compromisso institucional do projeto

O CyberShield AI Community assume como diretriz
o desenvolvimento de inteligência artificial
orientado à segurança, ética, transparência,
privacidade e responsabilidade.

A inovação tecnológica deverá ser acompanhada
por avaliação crítica, documentação científica,
gestão de riscos e supervisão humana.

O reconhecimento das limitações constitui parte
essencial do desenvolvimento responsável.

O CyberShield AI permanece um projeto defensivo,
experimental, educacional e colaborativo.

A explicabilidade amplia a transparência sobre a sensibilidade do
modelo, sem demonstrar causalidade ou eficácia operacional. Os resultados
científicos e as limitações observadas devem orientar a evolução, sem
substituir supervisão humana ou avaliação independente.

### Histórico da política

| Versão | Data | Alteração |
|---|---|---|
| 1.0.0 | 10/12/2026 | Política inicial de IA responsável para v3.4.0 |
| 1.1.0 | 15/12/2026 | Governança XAI, evidências experimentais, privacidade, supervisão, integridade e alinhamento ao Model Card v1.2.0 e à matriz de riscos v1.1.0 |

Esta revisão documental não modifica o código, o modelo, os parâmetros,
as baselines, a licença MIT ou a versão oficial do software.

---

CyberShield AI Community

Open Source Cybersecurity, Responsible AI,
Security Governance and Scientific Reproducibility.

Developed by Janice Lira dos Santos.

MIT License.
