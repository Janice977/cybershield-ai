# CyberShield AI — Contrato de implementação candidata das regras

**Versão:** 1.0.0  
**Data:** 17/12/2026  
**Etapa:** 11.4 — Qualidade das regras de detecção (CS35-04)  
**Estado:** proposta para revisão, anterior à implementação de código  
**Referência:** [RULE_IMPROVEMENT_PROTOCOL.md](RULE_IMPROVEMENT_PROTOCOL.md), v1.0.0, PR #45.

## 1. Finalidade

Especificar a primeira implementação incremental e os seus testes sem consultar
os conjuntos reservados. Distinguir diagnósticos de qualidade, alertas de
atividade e confirmação humana. A versão oficial continua v3.4.0. Não alterar
os critérios de detecção nesta primeira entrega de qualidade. Ganhos de
classificação serão hipótese separada, não consequência presumida do diagnóstico.

## 2. Referência e conferência local

A referência proposta pelo protocolo é o commit de integração do PR #44
(`00a3ede`, abreviado). A main após o PR #48 (`6164c66`, abreviado) contém
os manifestos reservados. Antes de implementar, registrar o SHA completo
escolhido, a árvore e as dependências; conferir se o motor desse commit é
idêntico à cópia recebida. Não confundir estes commits com a baseline histórica
v3.3.0. A identidade remota e o ambiente integral ainda não foram verificados.

Hashes calculados sobre as cópias locais em 17/12/2026:

| Arquivo | SHA-256 |
|---|---|
| `src/engine.py` | `8b4b90abc1ca9b12ccd61e8acf2920e1f1747422d53bef3c2ffd73beb8893002` |
| `docs/RULE_IMPROVEMENT_PROTOCOL.md` | `54c94fa16d40a734d602d908eae9527f037bac4f62f98d5c39420d14c128c451` |
| `data/evaluation_scenarios.json` | `21a649fece5acdd931d4170c758d957140d4fb8d8e0d6a07a83d0fe787597c37` |
| `reports/evaluation_baseline_v1.0.0.json` | `5fb238a82aefcaa6825060181b1a45cfd8bf349a04f8844ae7d483bfe9e3b49e` |
| `data/rule_improvement_development_v1.0.0.json` | `6df80a1651974c078cd0f2d997bdc3859b345e26f2a576b2a83145b4ed2292d8` |

Execução isolada do motor recebido, com substitutos mínimos de `src.version`
(VERSION = 3.4.0) e `src.processing_trace` (record_step sem efeitos). A
normalização e a detecção reais do arquivo foram executadas por cenário, com
janela de 10 min, 5 falhas e 4 contas. Somente os conjuntos histórico e de
desenvolvimento foram abertos. Nenhuma avaliação reservada foi executada.

| Regra | TP | TN | FP | FN |
|---|---:|---:|---:|---:|
| CSAI-001 | 10 | 7 | 3 | 0 |
| CSAI-002 | 10 | 7 | 3 | 0 |
| CSAI-003 | 6 | 6 | 4 | 4 |
| CSAI-004 | 7 | 5 | 5 | 3 |
| Total | 33 | 25 | 15 | 7 |

Desenvolvimento: 80 cenários, 300 registros, 280 válidos, 16 duplicados e
4 inválidos; oito alertas não alvo. Accuracy 72,5%; Precision 68,75%; Recall
82,5%; F1 75%; FPR 37,5%; FNR 17,5%. Histórico: 16 cenários, 36 eventos válidos,
zero inválidos, duplicados e alertas não alvo; 1 TP, TN, FP e FN por regra.
A execução não constitui teste completo de integração nem validação operacional.

## 3. Contrato de entrada: primeira entrega (qualidade)

Sem novos campos de entrada. Somente os campos já existentes serão avaliados.
Os registros são declarações não verificadas de fontes fornecidas pelo operador.
Nenhum campo comprova intenção, confiabilidade da origem ou autorização real.

| Campo | Semântica e validação diagnóstica |
|---|---|
| `timestamp` | Data/hora observada; interpretar conforme motor existente, exigir fuso e converter a UTC. Ausente ou inválida: diagnóstico e descarte existente. |
| `event_type` | Tipo declarado; texto não vazio; ausência, tipo inválido ou branco: diagnóstico. Não deduzir ataque de tipo desconhecido. |
| `src_ip` | Origem declarada de `login_failed`; texto não vazio e IPv4/IPv6 sintaticamente válido (biblioteca `ipaddress`); não prova identidade, localização ou autoria. |
| `username` | Conta declarada em `login_failed`; texto não vazio após teste de whitespace. Não usar nomes específicos como indicadores. |
| `asset` | Ativo declarado em `ot_setpoint_change` e `malware_detected`; texto não vazio. Ausência não prova benignidade. |
| `value` | Valor informado para alteração OT; manter a semântica e o limite históricos; não impor faixa operacional sem contexto do ativo. |
| `authorized` | Declaração sobre autorização OT, não confirmação. Booleanos JSON ou texto `true`/`false` após strip/lower. Outros valores, nulo, ausente e branco são indeterminados. Não tratar números como booleanos. |
| `source`, `event_id` | Par de identificadores explícitos não vazios; usados somente para deduplicação existente e identificação de registros conflitantes. Não provam autenticidade. Comparação exata, sem colapsar IDs de origens diferentes. |

Diagnósticos não modificam os valores normalizados, a deduplicação ou os
limiares. Uma eventual mudança da lógica de correlação exigirá proposta
separada, testes de regressão e avaliação com o conjunto de desenvolvimento.
Nenhuma nova informação contextual confiável está demonstrada pelos arquivos
atuais. Não introduzir supressão automática com base em sucesso de login,
texto livre ou dados faltantes.

## 4. Contrato de saída e integração (proposta)

Criar módulo `src/event_quality.py` com função pura
`assess_event_quality(rows) -> list[dict]`, trabalhando sobre registros brutos,
antes de perda de metadados pela normalização. A função não modifica `rows`,
não executa detecção, não consulta serviços e não escreve arquivos.

Cada diagnóstico contém apenas `code` (string estável), `field` (string ou
null), `count` (inteiro positivo), `unit` (`record` ou `identity_group`),
`message` (orientação estática) e `requires_human_review` (booleano).
Um único item por combinação `(code, field, unit)`, ordenado por código e
campo (null primeiro). Sem valores de campos, IPs, contas, ativos, IDs de
coletores, conteúdo livre ou mensagens de exceção contendo dados brutos.
Contagem por registro bruto ou grupo de identidade, conforme unidade. Não
somar contagens como se fossem número de eventos exclusivos. Um registro
pode satisfazer mais de uma condição.

A integração proposta é adicionar argumento opcional exclusivamente por nome
`diagnostics=None` a `read_events` e `normalize`. Quando for uma lista fornecida
pelo chamador, acrescentar diagnósticos uma única vez na normalização de dados
brutos; quando omitido, preservar comportamento e custo anteriores. A lista
não integra `detect`, `alert`, `triage`, `export_report` nem a população do
Isolation Forest. Não inserir diagnóstico como alerta ou mudar a severidade.
O futuro dashboard pode apresentar diagnósticos em área separada após revisão.
Manter a API existente, `stats` com os mesmos três campos e as saídas de
alertas sem alterações nesta entrega. Não reutilizar registros já normalizados
para inferir qualidade perdida dos originais.

### 4.1. Códigos de diagnóstico

| Código | Campo | Unidade | Condição / orientação |
|---|---|---|---|
| `INVALID_RECORD` | null | record | Registro não é objeto; revisar formato. |
| `INVALID_TIMESTAMP` | timestamp | record | Timestamp ausente, inválido ou sem fuso; revisar relógio e ingestão. |
| `MISSING_FIELD` | campo relevante | record | Ausente, nulo ou texto vazio/branco; obter evidência complementar. |
| `INVALID_FIELD` | campo relevante | record | Tipo incompatível ou IP sintaticamente inválido; revisar coleta. |
| `EXACT_DUPLICATE` | event_id | record | Repetição após primeira ocorrência, com identidade explícita e igualdade canônica integral de registro válido, conforme normalização. |
| `CONFLICTING_EVENT_ID` | event_id | identity_group | Mesmo par source/event_id, pelo menos dois registros válidos com conteúdos canônicos distintos; preservar e confrontar evidências. |
| `OUT_OF_ORDER` | timestamp | record | Timestamp válido anterior ao maior timestamp válido já observado na ordem de chegada; revisar ordenação, sem inferir atividade suspeita. |
| `OT_AUTH_UNKNOWN` | authorized | record | Autorização ausente, nula, branca ou inválida; solicitar validação humana. |
| `OT_AUTH_CONFLICT` | authorized | identity_group | Mesmo par source/event_id com relatos OT válidos `true` e `false`; autorização indeterminada, revisar ambas as evidências. |

Para campos gerais relevantes, verificar `event_type` em todo objeto, e campos
específicos somente nos tipos citados na seção 3. Evitar emitir MISSING_FIELD
ou INVALID_FIELD em `authorized` quando OT_AUTH_UNKNOWN já representa a lacuna.
Para os diagnósticos de identidade usar a mesma serialização canônica da
normalização (`sort_keys`, `ensure_ascii`, separadores compactos, `allow_nan=False`);
se não for serializável, não deduzir igualdade ou conflito. Para ordenação,
ignorar registros com timestamp inválido. Avaliar a qualidade sem classificar
malícia. Revisão humana é necessária para todos os códigos, com investigação
proporcional ao contexto; não equivale a escalonamento automático.

## 5. Testes antes da integração

- Testes unitários de cada código, inclusive nulo, whitespace, tipos inválidos,
  timestamps com fuso equivalente e registros não objeto.
- Duplicatas exatas, identificadores repetidos com conteúdo diferente, origens
  distintas, conflitos OT e conflitos de tipo de evento.
- Garantir que dados brutos não apareçam no diagnóstico e a entrada permaneça
  intacta; ordenação determinística e contagens por unidade.
- Preservar IDs, evidências, severidades, normalização, recorrência e contagens
  de todos os alertas em relação à referência para esta mudança exclusivamente
  diagnóstica. Testar os 16 históricos e os 80 de desenvolvimento, incluindo
  alertas não alvo. Testar permutação consistente de identificadores.
- Verificar `read_events` JSON/CSV, limites de 5 MB e 20.000 registros, argumentos
  opcionais e compatibilidade de `triage`, `export_report`, dashboard, anomaly e
  XAI; não modificar a população de alertas sem avaliação separada.
- Executar a suíte integral em Python 3.11 e 3.12, Bandit e avaliação histórica.
  Registrar falhas e resolver antes de aceitar. Nenhuma cobertura é presumida.

## 6. Sequência de implementação e aceitação

1. Revisar e aprovar este contrato; registrar a referência completa conforme
   seção 2. Este arquivo não autoriza mudanças em limiares nem aprovação da
   eficácia do candidato.
2. Implementar e testar `src/event_quality.py` sem modificar as regras.
3. Integrar a coleta opcional no motor e verificar regressão e consumidores.
4. Avaliar somente o desenvolvimento e registrar a correspondência dos
   diagnósticos com `quality_conditions`, com mapeamento explícito entre os
   códigos e as condições. Os rótulos de qualidade não são necessariamente
   exaustivos; ausência de anotação não é prova de ausência de condição.
5. Propor separadamente mudanças de detecção apenas se justificadas por
   informação observável; comparar sob parâmetros históricos, sem atalhos
   por identificadores, famílias, descrições ou rótulos.
6. Congelar candidato e referência completos, ambientes e parâmetros, antes
   da abertura dos reservados. Verificar SHA-256 das cópias locais nessa fase.
7. Executar comparação e registrar decisão conforme seções 8–12 do protocolo.

Critérios do protocolo para ganho de detecção permanecem inalterados: F1 global
estritamente superior, FPR global não superior, recall global não inferior e
nenhuma regra com aumento de FP ou FN no mesmo teste reservado. Uma entrega de
qualidade isolada não é uma declaração de melhoria de detecção; exige critérios
próprios, regressões analisadas e aprovação explícita. Não ajustar critérios após
abertura dos conjuntos reservados. Preservar baseline e datasets originais.

## 7. Limitações e governança

Cenários sintéticos não representam prevalência real nem validam uso operacional.
O teste reservado não é independente apenas por possuir hash; a revisão e a
custódia externas continuam pendentes. Não abrir seus conteúdos durante os
ajustes. O motor permanece offline-first, educacional, sem remediação automática,
sem coleta adicional de dados e sem alteração do Isolation Forest. Não reduzir
riscos residuais automaticamente. A integração deste documento não comprova
implementação, cobertura de testes, nem melhora de precisão ou recall.

---

**CyberShield AI Community**

*Intelligent Defense. Responsible AI. Trusted Governance.*
