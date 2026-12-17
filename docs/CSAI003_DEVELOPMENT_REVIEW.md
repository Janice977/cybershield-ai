# CyberShield AI — Revisão científica de desenvolvimento CSAI-003

**Versão:** 1.0.0  
**Data:** 17/12/2026  
**Etapa:** 11.4.28 — Segurança OT  
**Estado:** revisão e testes de regressão; lógica de detecção inalterada.

## 1. Escopo e rastreabilidade

Seguir o [protocolo científico](RULE_IMPROVEMENT_PROTOCOL.md), especialmente H2 e a seção 6.2, e o [contrato de implementação](RULE_IMPROVEMENT_IMPLEMENTATION_CONTRACT.md). O PR #54 foi integrado no commit abreviado `22321f9`, conforme os workflows informados. A identidade integral da árvore remota e o SHA completo da referência científica ainda não foram verificados. A análise usa as seguintes cópias locais, sem alterações nos originais:

| Arquivo | SHA-256 |
|---|---|
| Motor candidato após revisão CSAI-002 | `daeb322c20e5c148aff433bf3af3ea2781ab4d475e75a7016e111407ba51fb70` |
| Dataset histórico | `21a649fece5acdd931d4170c758d957140d4fb8d8e0d6a07a83d0fe787597c37` |
| Dataset de desenvolvimento | `6df80a1651974c078cd0f2d997bdc3859b345e26f2a576b2a83145b4ed2292d8` |
| Contrato de implementação | `05769434a013be4e866971ded5eab334f94739200c93eb819d4fff8875513a21` |

Somente os conjuntos histórico (16) e de desenvolvimento (80) foram usados. Os 160 testes reservados e 40 desafios não foram abertos ou executados. A unidade de classificação é a presença de pelo menos um alerta da regra alvo por cenário. Os parâmetros históricos foram preservados.

## 2. Resultados exploratórios e causas dos erros

| Regra | TP | TN | FP | FN |
|---|---:|---:|---:|---:|
| CSAI-001 | 10 | 7 | 3 | 0 |
| CSAI-002 | 10 | 8 | 2 | 0 |
| CSAI-003 | 6 | 6 | 4 | 4 |
| CSAI-004 | 7 | 5 | 5 | 3 |
| Total | 33 | 26 | 14 | 7 |

Na CSAI-003: Accuracy, Precision, Recall e F1 = 60%; FPR e FNR = 40%. Resultados globais de desenvolvimento: Accuracy 73,75%; Precision 70,21%; Recall 82,50%; F1 75,86%; FPR 35%. Não houve mudança de classificação nesta entrega.

| Casos | Resultado observado | Limitação |
|---|---|---|
| RD-041, 042, 045, 046 | FN | Autorização ausente, branca, inválida ou nula; sem evidência explícita de não autorização. |
| RD-051, 052 | FP | Relatos conflitantes do mesmo identificador de origem/evento. |
| RD-056 | FP | Manutenção rotulada como não autorizada, com repetição exata. |
| RD-060 | FP | Ativo em branco e declaração incorreta de não autorização. |

## 3. Equivalência observável e decisão conservadora

Oito pares com rótulos opostos foram confirmados por comparação de registros brutos, preservando presença de campos, valores não identificadores, ordem, tempos relativos e relações de igualdade dos identificadores (ativo, origem e evento). Somente o tempo absoluto e os nomes não brancos desses identificadores são abstraídos. Cada par apresenta a mesma decisão binária, os mesmos diagnósticos agregados e as mesmas estatísticas de normalização.

| Positivo | Negativo | Tipo |
|---|---|---|
| RD-041 | RD-043 | Autorização ausente |
| RD-042 | RD-044 | Autorização branca |
| RD-045 | RD-047 | Autorização inválida |
| RD-046 | RD-048 | Autorização nula |
| RD-049 | RD-051 | Relatos contraditórios |
| RD-050 | RD-052 | Relatos contraditórios em ordem inversa |
| RD-053 | RD-056 | Repetição exata de relato de não autorização |
| RD-058 | RD-060 | Ativo em branco |

Não há evidência adicional confiável no contrato atual para distinguir os rótulos dentro desses pares. Essa equivalência depende da representação adotada; não é identidade byte a byte, prova de independência estatística ou limite geral de desempenho operacional.

**Decisão:** preservar a regra binária atual. A declaração de `false` gera um alerta heurístico para revisão; a declaração de `true` não confirma manutenção legítima; autorização indeterminada não confirma ataque nem benignidade. Não suprimir alertas por conflito, falta de ativo ou duplicação de observações distintas. A deduplicação de repetições exatas continua funcionando. Não converter diagnósticos em alertas positivos para elevar Recall. Nos conflitos, a observação que declara não autorização mantém seu alerta; o diagnóstico separado registra que a autorização real está indeterminada. Nenhuma intervenção remota ou automática em equipamentos industriais é autorizada pelo motor.

## 4. Diagnósticos e supervisão humana

| Condição primária | Cenários com diagnóstico correspondente |
|---|---:|
| `OT_AUTH_UNKNOWN/authorized` (record) | 8/8 |
| `OT_AUTH_CONFLICT/authorized` (identity_group) | 4/4 |
| `EXACT_DUPLICATE/event_id` (record) | 4/4 |
| `MISSING_FIELD/asset` (record) | 4/4 |
| Total | 20/20 |

Cada cenário teve uma ocorrência da condição primária acima e orientação de revisão humana. Os quatro casos conflitantes também emitiram `CONFLICTING_EVENT_ID`; os quatro casos com repetição emitiram `OUT_OF_ORDER`. A suíte anterior verifica ainda a correspondência das 66 anotações de qualidade dos 80 cenários. Essas verificações não medem precisão ou recall operacional dos diagnósticos. Os diagnósticos são opcionais na ingestão/normalização, agregados por código e campo, não vinculados a cada alerta individual e não confirmam intenção ou autorização efetiva. Sua apresentação ao operador depende do consumidor solicitar e apresentar a saída separada.

## 5. Testes de regressão

Arquivo novo: `tests/test_csai003_development.py`. Foram adicionados 53 casos pytest: 20 de resultados e diagnósticos de desenvolvimento, oito pares de equivalência, 14 representações de autorização, um caso de campo ausente, quatro de conflito, um de independência de identidades por origem, quatro de deduplicação e um de distribuição/matriz de confusão.

Execução local isolada em Python 3.13.5: **129/129 testes anteriores** e **182/182 testes após adição**. Compilação do novo arquivo aprovada. Os testes anteriores incluem os digests de regressão dos 16 históricos e 80 de desenvolvimento (conforme revisão CSAI-002). Foi confirmado que o hash do motor copiado permaneceu igual. Usados substitutos mínimos de `src.version` (3.4.0) e `src.processing_trace` (record_step sem efeitos). A suíte integral do repositório, Python 3.11/3.12, Bandit e os workflows do novo PR ainda devem ser executados pelo CI.

## 6. Limitações e continuidade

Não foi introduzido novo campo contextual nem mudança no motor, no Isolation Forest, nos limiares, nos IDs ou no schema de saída. Sem evidência confiável de autorização real, os erros binários observados permanecem. A hipótese H2 é apoiada apenas quanto à identificação das condições sintéticas de qualidade; não se demonstra superioridade de classificação. A revisão de CSAI-004, o congelamento da referência e do candidato com SHA completo, a conferência dos manifestos reservados e a avaliação comparativa conforme critérios originais permanecem pendentes. Nenhuma alegação de eficácia operacional, validação externa ou redução de risco residual é sustentada por esta revisão.

---

**CyberShield AI Community**

*Intelligent Defense. Responsible AI. Trusted Governance.*
