# CyberShield AI — Protocolo científico de aprimoramento das regras de detecção

**Versão do protocolo:** 1.0.0  
**Etapa:** 11.4 — Qualidade das regras de detecção (v3.5.0)  
**Item do roadmap:** CS35-04  
**Data:** 15/12/2026  
**Autora e manutenção:** Janice Lira dos Santos — CyberShield AI Community  
**Estado:** proposta metodológica para revisão, anterior à implementação candidata e à avaliação adicional.

## 1. Objetivo e escopo

Investigar as limitações das quatro regras existentes, propor melhorias defensivas
na qualidade das evidências e avaliar se as mudanças melhoram a classificação
em cenários sintéticos adicionais, sem degradar controles existentes.

A unidade primária é o par cenário–regra-alvo (`scenario_target_rule`),
compatível com a avaliação histórica. O resultado binário indica presença ou
ausência de pelo menos um alerta da regra-alvo, não confirmação de incidente.
A avaliação não mede eficácia operacional, atribuição de autoria, probabilidade
de ataque ou desempenho do Isolation Forest.

O estudo permanece offline-first, educacional e experimental. Não inclui
intervenções em ativos, bloqueios automáticos, consultas externas, coleta de
credenciais, uso de registros reais ou alterações do modelo de IA.
A versão oficial permanece v3.4.0 durante o desenvolvimento da v3.5.0.

## 2. Referências e integridade histórica

Preservar os arquivos originais, sem substituir resultados desfavoráveis:

| Artefato | Referência |
|---|---|
| Dataset histórico | [data/evaluation_scenarios.json](../data/evaluation_scenarios.json) |
| Relatório histórico | [reports/evaluation_baseline_v1.0.0.json](../reports/evaluation_baseline_v1.0.0.json) |
| Implementação | [src/engine.py](../src/engine.py) |
| Metodologia anterior | [Scientific Evaluation](EVALUATION.md) |
| Planejamento | [Roadmap](ROADMAP.md) |

SHA-256 recalculados sobre as cópias recebidas para revisão em 15/12/2026:

```text
Dataset histórico:
21a649fece5acdd931d4170c758d957140d4fb8d8e0d6a07a83d0fe787597c37

Relatório histórico:
5fb238a82aefcaa6825060181b1a45cfd8bf349a04f8844ae7d483bfe9e3b49e

Motor recebido para revisão:
8b4b90abc1ca9b12ccd61e8acf2920e1f1747422d53bef3c2ffd73beb8893002
```

O hash do dataset coincide com o campo `dataset_sha256` do relatório.
O relatório registra motor v3.3.0, dataset v1.0.0 e schema 1.0.
A cópia do motor recebida em 15/12 foi executada localmente, com substitutos
mínimos para `src.version` e `src.processing_trace`. Os 16 resultados e as
contagens de alertas-alvo coincidiram com o relatório; 36 eventos válidos,
zero inválidos, zero duplicados e zero alertas de regras não alvo foram
observados nesses cenários. Não se executou a suíte integral, nem se verificou
a identidade do arquivo com uma tag ou commit remoto nessa conferência.

Antes da implementação candidata, congelar a referência de comparação em um
commit identificado do repositório (a main após PR #44, `00a3ede`, é a proposta
inicial). Conferir o hash do motor efetivamente utilizado e registrar o SHA
completo, a árvore de código e as dependências. Divergências devem ser
investigadas, não ocultadas. O motor histórico v3.3.0 e essa referência de
comparação não devem ser tratados como versões necessariamente idênticas.

## 3. Diagnóstico inicial

### 3.1. Baseline histórica — resultados conhecidos

| Regra | TP | TN | FP | FN | Casos |
|---|---:|---:|---:|---:|---:|
| CSAI-001 | 1 | 1 | 1 | 1 | 4 |
| CSAI-002 | 1 | 1 | 1 | 1 | 4 |
| CSAI-003 | 1 | 1 | 1 | 1 | 4 |
| CSAI-004 | 1 | 1 | 1 | 1 | 4 |
| Total | 4 | 4 | 4 | 4 | 16 |

Accuracy, Precision, Recall, F1, FPR e FNR: 50% no total e por regra.
O conjunto balanceado e intencionalmente desafiador não representa a
prevalência real de ataques. Seus resultados são conhecidos e o conjunto
pode ser usado para diagnóstico e regressão, não como teste inédito.

### 3.2. Erros e limitações da informação

| Regra | FP histórico | FN histórico | Limitação observada |
|---|---|---|---|
| CSAI-001 | BF-003: credenciais legítimas desatualizadas | BF-004: evidência observada limitada | Contagem de falhas por origem não determina intenção. |
| CSAI-002 | PS-003: endereço de rede compartilhado | PS-004: telemetria incompleta | Contagem de contas distintas não distingue contexto legítimo e suspeito. |
| CSAI-003 | OT-003: manutenção rotulada incorretamente | OT-004: metadado de autorização ausente | O campo de autorização pode estar incorreto ou ausente. |
| CSAI-004 | MW-003: notificação incorreta | MW-004: ausência de notificação correspondente | A regra depende do relato de detecção do endpoint. |

Os pares BF-001/BF-003, PS-001/PS-003, OT-001/OT-003,
MW-001/MW-003 e MW-002/MW-004 possuem estruturas equivalentes após
renomeação consistente dos identificadores de entidades, mas rótulos opostos.
Essa observação é sobre a informação semântica disponível, não igualdade
literal de todos os eventos. Um classificador invariante a identificadores
arbitrários e restrito a esses padrões não pode distinguir cada par.
Não utilizar nomes de contas, IPs sintéticos, identificadores de ativos,
IDs dos cenários ou suas descrições como atalhos para obter acertos.

Não se pode recuperar uma ameaça não observada apenas alterando a regra.
Ausência de metadado não comprova autorização, malícia ou benignidade.

## 4. Questões e hipóteses de pesquisa

| ID | Hipótese a avaliar | Evidência requerida |
|---|---|---|
| H1 | Validação de campos e informação contextual autorizada podem melhorar a qualidade das evidências de autenticação. | Casos rotulados previamente, comparação pareada e análise por família. |
| H2 | A distinção explícita de estado desconhecido em OT pode aumentar a identificação de lacunas de informação sem afirmar não autorização. | Testes de estados válidos, ausentes, inválidos e conflitantes. |
| H3 | Separar relato de malware de confirmação de incidente pode melhorar a interpretação e rastreabilidade. | Testes de contrato de saída e avaliação das mensagens e evidências. |
| H4 | Informações contextuais confiáveis, quando disponíveis, podem melhorar a discriminação binária em relação à referência. | Comparação no mesmo conjunto reservado, com análise de FP e FN. |
| H5 | O aprimoramento pode preservar os comportamentos defensivos e a compatibilidade existentes. | Testes de regressão, de segurança e de integração. |

H1–H5 são hipóteses, não conclusões. É admissível que a mudança melhore
apenas a comunicação da incerteza, sem ganho de Accuracy, Precision ou Recall.
Resultados nulos ou negativos deverão ser preservados e discutidos.

## 5. Contrato de entrada e princípios de implementação

O motor recebido normaliza `timestamp`, `event_type`, `src_ip`, `username`,
`asset`, `value` e `authorized`. A validação de timestamp exige fuso horário e
normaliza para UTC. A deduplicação conservadora depende de identificadores
explícitos de origem e evento e da igualdade do conteúdo original.

A proposta deve preservar esses comportamentos, os limites existentes de
entrada (5 MB, até 20.000 registros), as interfaces públicas e a ausência
de remediação automática. Qualquer mudança incompatível exige revisão
explícita de schema, consumidores e testes.

Se forem necessários novos campos contextuais, definir antes do código:
semântica, tipo, valores permitidos, origem, autorização, atualidade,
validade, conflitos e comportamento na ausência do campo. O contexto deve
ser uma evidência disponível no momento da análise, não o rótulo verdadeiro
do cenário disfarçado. Não aceitar texto livre ou declaração não verificada
como prova suficiente para suprimir alerta.

Não incorporar dados pessoais desnecessários. Identificadores sintéticos
servem apenas para correlação e associação, nunca como indicadores fixos de
malícia ou benignidade. Dados desconhecidos, inválidos e conflitantes devem
ser tratados explicitamente, sem conversões silenciosas em certeza.

## 6. Direção das mudanças candidatas

### 6.1. Autenticação — CSAI-001 e CSAI-002

Avaliar qualidade dos campos relevantes, consistência de identidade e origem,
evidências disponíveis e contexto autorizado. Evitar exceções automáticas
por nome de conta ou endereço de origem. Preservar os alertas baseados em
indícios quando a informação contextual for inconclusiva.

A revisão deverá distinguir qualidade da evidência, confiança na fonte e
classificação de atividade. Qualquer mudança dos critérios de detecção deve
ser justificada e avaliada separadamente de alterações de apresentação.

### 6.2. Segurança OT — CSAI-003

Distinguir autorização informada, não autorização informada e estado
indeterminado (ausente, inválido ou conflitante). Mesmo um valor informado
não prova a situação real. O estado indeterminado deve resultar em orientação
de revisão da evidência, e não em declaração automática de ataque ou de
manutenção legítima. Não realizar ações sobre equipamentos industriais.

### 6.3. Malware — CSAI-004

Preservar a distinção entre uma notificação da fonte e incidente confirmado.
A ausência de uma notificação não prova ausência de malware. Avaliar somente
contexto que possa ser sustentado por evidências autorizadas disponíveis.
Não apresentar o motor como antivírus ou substituto de análise de endpoint.

### 6.4. Saídas e revisão humana

Separar alertas de detecção, diagnósticos de qualidade de dados e orientações
para investigação. A representação exata será especificada antes da
implementação. Um diagnóstico de telemetria insuficiente não será contado
como alerta positivo da regra-alvo apenas para melhorar Recall.
A severidade e a classificação experimental de IA não devem ser alteradas
por um diagnóstico sem critério próprio e validação documentada.

Manter identificadores determinísticos de alertas; verificar estabilidade
para a mesma entrada e a mesma implementação. Se a evidência ou semântica
mudar, registrar as consequências sobre IDs e compatibilidade, sem prometer
identidade entre versões para alertas materialmente diferentes.

## 7. Desenho do conjunto adicional de avaliação

Proposta inicial de dimensão, sujeita à aprovação antes da geração:

| Regra | Desenvolvimento | Teste reservado | Desafios sem rótulo conclusivo |
|---|---:|---:|---:|
| CSAI-001 | 20 (10 + / 10 −) | 40 (20 + / 20 −) | 10 |
| CSAI-002 | 20 (10 + / 10 −) | 40 (20 + / 20 −) | 10 |
| CSAI-003 | 20 (10 + / 10 −) | 40 (20 + / 20 −) | 10 |
| CSAI-004 | 20 (10 + / 10 −) | 40 (20 + / 20 −) | 10 |
| Total | 80 | 160 | 40 |

Total proposto: 280 novos cenários sintéticos, além dos 16 históricos.
A dimensão é uma escolha de viabilidade, não cálculo de poder estatístico.
Nenhum desses novos cenários foi criado ou avaliado neste documento.

### 7.1. Famílias de casos

Incluir famílias distintas de atividade legítima, atividade suspeita
simulada, qualidade de dados, evidências conflitantes, repetição de eventos,
variações de contexto e casos de fronteira. Para cada família, documentar
origem sintética, justificativa dos rótulos e evidências disponíveis.
Incluir casos em que os dados não permitem distinguir o contexto verdadeiro;
não atribuir certeza artificial por construção do dataset.

### 7.2. Rotulagem e prevenção de vazamento

- Definir `expected_positive` como booleano para casos conclusivos segundo
  a verdade de referência do cenário, e `null` para desafios inconclusivos.
- Registrar justificativa e família antes de observar previsões dos motores.
- Distinguir a verdade sintética do contexto que o motor pode efetivamente
  observar. Não passar descrições, rótulos ou IDs de cenário ao detector.
- Separar famílias de geração entre desenvolvimento e teste, não apenas IPs,
  nomes, horários ou sementes. Verificar duplicatas e equivalências
  estruturais entre conjuntos; registrar colisões intencionais e limitações.
- Reservar os casos de teste e desafios fora do processo de ajuste. Fixar
  protocolo, dataset, rótulos e critérios por hashes e registro datado antes
  da execução de avaliação; congelar o candidato antes da abertura do teste.
- Quando viável, uma pessoa não envolvida na implementação deverá custodiar
  ou revisar o teste. Se isso não for possível, registrar a limitação e
  evitar alegação de teste cego ou validação externa. Em repositório público,
  não publicar o conteúdo reservado antes do congelamento do candidato.
- Se o teste for consultado para desenvolver uma correção, classificá-lo
  como conhecido e usar um novo conjunto reservado para nova avaliação.

## 8. Procedimento experimental comparativo

1. Registrar a referência congelada e a versão do protocolo aprovada.
2. Validar o schema dos datasets, as contagens, os rótulos e os hashes.
3. Executar a referência e o candidato no conjunto de desenvolvimento;
   utilizar somente esse conjunto e testes de regressão para ajustes.
4. Congelar o candidato, suas configurações e o contrato de saída.
5. Executar os dois motores sobre cópias idênticas dos cenários reservados,
   isoladamente por cenário, sem reutilização de estado entre eles.
6. Usar os parâmetros históricos (janela de 10 minutos, cinco falhas,
   quatro contas) como referência comparável; qualquer configuração
   alternativa deve estar pré-registrada, com resultados separados.
7. Registrar normalização, descartes, duplicatas, alertas da regra-alvo,
   alertas de outras regras, diagnósticos, erros e decisões por cenário.
8. Repetir a execução em processos separados no mesmo ambiente, registrar
   versões e hashes, e comparar os campos determinísticos dos resultados.
9. Registrar também os resultados dos 16 cenários históricos como regressão,
   em seção separada do teste adicional.
10. Publicar resultados favoráveis e desfavoráveis e a decisão fundamentada.

Falha de execução em cenário não equivale a resultado negativo correto.
Uma avaliação incompleta não será usada para aceitar desempenho. Registrar
falhas, denominadores, causas e condições de eventual repetição.

## 9. Métricas e interpretação

Para casos conclusivos, `predicted_positive` é verdadeiro somente quando
há pelo menos um alerta da regra-alvo. Recalcular a matriz de confusão e
as métricas globais (microagregadas) e por regra:

| Métrica | Fórmula |
|---|---|
| Accuracy | (TP + TN) / (TP + TN + FP + FN) |
| Precision | TP / (TP + FP) |
| Recall | TP / (TP + FN) |
| F1-Score | 2 TP / (2 TP + FP + FN) |
| FPR | FP / (FP + TN) |
| FNR | FN / (FN + TP) |

Denominador zero: registrar `null` e motivo; não substituir por 0 ou 100%.
Relatar contagens absolutas, diferenças em pontos percentuais, transições
pareadas de acerto/erro e resultados por família. Distinguir efeitos entre
regras de métricas da regra-alvo. Quando houver rótulos explícitos para
regras não alvo, avaliá-los separadamente; caso contrário, relatar apenas
contagens de alertas adicionais, sem presumir falsos positivos.

Desafios `null` ficam fora da matriz de confusão. Relatar sinalizações,
diagnósticos e completude das mensagens de revisão humana. Não interpretar
sinalização ou abstenção como acerto. Se houver diagnósticos de qualidade,
medir sua correspondência com condições de qualidade rotuladas separadamente;
não misturar esse resultado com detecção de atividade.

Não calcular ROC-AUC ou Average Precision para pontuações inexistentes;
este protocolo avalia regras com saída binária, não o Isolation Forest.
A comparação é descritiva; o conjunto sintético e a dependência por família
limitam inferência estatística e generalização.

## 10. Critérios de aceitação propostos

Os critérios abaixo deverão ser aprovados antes do desenvolvimento candidato
e da abertura do teste. Não serão flexibilizados retrospectivamente para
favorecer um resultado.

### 10.1. Requisitos obrigatórios de qualidade

- Todos os casos previstos avaliados, sem erros de execução não resolvidos.
- Baseline e dataset históricos preservados byte a byte.
- Testes existentes e novos aprovados em Python 3.11 e 3.12; Bandit e
  workflow de avaliação científica aprovados, sem desativar controles
  para obter sucesso. Revisar resultados e avisos relevantes.
- Testes de dados ausentes, inválidos, duplicados e conflitantes; estabilidade
  de IDs, recorrência, correlação, contrato de saída e compatibilidade.
- Sem ampliação da finalidade, coleta indevida de dados, ações automáticas,
  alterações não justificadas do Isolation Forest ou ativação de upload público.
- Repetibilidade dos resultados determinísticos sob as mesmas condições.
- Preservar alertas corretos históricos como critério de regressão; mudança
  intencional excepcional exige justificativa e aprovação explícita, não
  alteração da baseline ou omissão dos resultados.

### 10.2. Critério proposto para declarar melhoria de detecção

No teste reservado, com os dois motores avaliados sobre os mesmos casos e
com métricas definidas:

- F1 global estritamente superior ao da referência;
- FPR global não superior e Recall global não inferior aos da referência;
- nenhuma regra com aumento de FP ou FN em relação à referência no mesmo
  conjunto reservado;
- registrar efeitos não previstos e revisar qualquer regressão relevante
  por família e nos alertas não alvo.

Esses critérios conservadores são uma proposta do projeto para este estudo,
não exigências universais de segurança. Se não forem atendidos, não declarar
melhoria global de detecção. Uma melhoria exclusivamente de transparência,
qualidade dos dados ou triagem poderá ser avaliada e integrada separadamente,
com critérios próprios, regressões analisadas e aprovação explícita.

As metas aspiracionais do roadmap (Precision e Recall >= 90%, F1 >= 0,90,
FPR <= 5% e cobertura de testes >= 85% no escopo declarado) permanecem
referências de pesquisa. Registrar se foram ou não atingidas, sem confundi-las
com garantias de produção. A cobertura requer medição própria; o sucesso do
Pytest não prova um percentual de cobertura.

## 11. Testes e segurança de integração

Planejar testes unitários, de regressão e de integração para normalização,
correlação, preservação de evidências, campos opcionais e diagnósticos.
Verificar que contexto ausente ou conflitante não produz certeza indevida.
Testar permutação consistente de identificadores sintéticos, mantendo as
relações entre eventos, para detectar dependência indevida de nomes fixos.

Verificar compatibilidade com `triage`, `export_report`, dashboard,
`src/anomaly.py` e a camada de XAI, especialmente os campos consumidos
pelo modelo experimental. A eventual mudança na população de alertas ou nas
features derivadas requer análise de impacto e não autoriza reutilizar
resultados anteriores como validação da nova população.

Preservar limites de processamento, deduplicação conservadora e privacidade.
Não incluir telemetria sensível nos logs de CI ou em artefatos públicos.
A auditoria de dependências será revisada antes do lançamento conforme
os critérios gerais do roadmap.

## 12. Relatórios e reprodutibilidade

Gerar artefatos novos e versionados, sem sobrescrever os históricos.
Nomes propostos (ainda não criados):

| Artefato | Finalidade |
|---|---|
| `data/rule_improvement_development_v1.0.0.json` | Conjunto de desenvolvimento |
| `data/rule_improvement_test_v1.0.0.json` | Teste reservado, publicar após congelamento |
| `data/rule_improvement_challenges_v1.0.0.json` | Casos inconclusivos |
| `reports/rule_improvement_evaluation_v1.0.0.json` | Resultado comparativo |
| `docs/RULE_IMPROVEMENT_RESULTS.md` | Análise científica e decisão |

O relatório deverá registrar versão de schema, protocolo, commits completos,
hashes dos arquivos e datasets, parâmetros, ambiente, versões de dependências,
contagens por cenário, resultados agregados e por regra, erros, divergências,
limitações e condições da execução. Separar metadados voláteis dos resultados
determinísticos para comparação; nunca ignorar divergências relevantes.
Preservar evidências brutas e hashes mesmo se houver diferenças de ambiente.
Usar novos caminhos em novas execuções; não sobrescrever baseline nem teste.

## 13. Governança, privacidade e riscos

Aplicar as diretrizes do [Model Card](MODEL_CARD.md), da
[Risk Matrix](RISK_MATRIX.md) e da [Responsible AI Policy](RESPONSIBLE_AI_POLICY.md).
A revisão deverá considerar especialmente falsos positivos e negativos,
qualidade da telemetria, dependência do motor para a IA, interpretações
indevidas, privacidade e integridade científica (R-01, R-02, R-10, R-11,
R-14, R-16, R-17, R-20, R-23, R-27 e R-28 da matriz v1.1.0).

Manter supervisão humana e registrar decisões. A existência de controles,
a aprovação de workflows e os resultados sintéticos não comprovam eficácia
operacional ou aceitação de risco residual. Nenhum risco será reduzido
automaticamente por este protocolo. Revisar os riscos residuais na etapa
11.7, com evidências e justificativas. A demonstração pública permanece
restrita a dados sintéticos.

## 14. Sequência de trabalho

- [x] Diagnóstico da baseline histórica.
- [x] Investigação dos cenários e limitações da telemetria.
- [x] Revisão do motor recebido e reprodução isolada dos resultados históricos.
- [ ] Aprovação e integração deste protocolo (11.4.4).
- [ ] Construção e revisão do conjunto adicional; congelamento e reserva.
- [ ] Implementação candidata e testes, com revisão em pull requests.
- [ ] Avaliação científica comparativa e análise de regressões.
- [ ] Documentação dos resultados, decisão e validação final da etapa 11.4.

Nenhuma alteração no motor, dataset novo ou resultado de melhoria é declarado
implementado nesta versão do protocolo. A aprovação documental não significa
aprovação do candidato. O projeto permanece experimental e educacional.

## 15. Histórico do protocolo

| Versão | Data | Alteração |
|---|---|---|
| 1.0.0 | 15/12/2026 | Proposta inicial: diagnóstico, hipóteses, desenho experimental, métricas, critérios de aceitação e governança. |

---

**CyberShield AI Community**

*Intelligent Defense. Responsible AI. Trusted Governance.*

Developed by Janice Lira dos Santos. MIT License.
