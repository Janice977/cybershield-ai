# CyberShield AI — Revisão de desenvolvimento da regra CSAI-001

**Versão:** 1.0.0  
**Data:** 17/12/2026  
**Etapa:** 11.4.24 — Qualidade das regras de detecção  
**Estado:** revisão de desenvolvimento; nenhuma mudança na lógica de detecção nesta entrega.

## 1. Escopo e referência

Aplicar as etapas 4 e 5 da seção 6 do [contrato de implementação](RULE_IMPROVEMENT_IMPLEMENTATION_CONTRACT.md), seguindo o [protocolo científico](RULE_IMPROVEMENT_PROTOCOL.md). A integração diagnóstica do PR #52 foi confirmada pelos workflows informados para o commit abreviado `aebb9c0`. Nesta revisão foram usadas cópias locais dos seguintes arquivos:

| Arquivo | SHA-256 |
|---|---|
| `src/engine.py` (cópia da integração diagnóstica) | `d627d97af428eb71e74afffe552b8b3b15577abc0a85f8a4c730e18d4ad080d3` |
| `data/rule_improvement_development_v1.0.0.json` | `6df80a1651974c078cd0f2d997bdc3859b345e26f2a576b2a83145b4ed2292d8` |
| `docs/RULE_IMPROVEMENT_IMPLEMENTATION_CONTRACT.md` | `05769434a013be4e866971ded5eab334f94739200c93eb819d4fff8875513a21` |

A correspondência integral da árvore remota e o SHA completo da referência científica não foram verificados. Os 160 casos de teste reservado e os 40 desafios não foram abertos nem executados nesta revisão. O motor e os datasets originais não foram modificados. A referência histórica continua distinta do motor de desenvolvimento atual.

## 2. Resultado da CSAI-001

Unidade: presença de pelo menos um alerta da regra alvo por cenário. Parâmetros originais: janela de 10 minutos, limiar de 5 falhas, 4 contas para a CSAI-002. Resultados exploratórios no desenvolvimento, sem estimativa de prevalência operacional.

| TP | TN | FP | FN | Casos |
|---:|---:|---:|---:|---:|
| 10 | 7 | 3 | 0 | 20 |

| Métrica | Resultado |
|---|---:|
| Accuracy | 85,00% |
| Precision | 76,92% |
| Recall | 100,00% |
| F1 | 86,96% |
| FPR | 30,00% |
| FNR | 0,00% |

Os resultados reproduzem a contagem da regra registrada no contrato. Não constituem ganho de classificação. Os demais resultados por regra no desenvolvimento foram também reproduzidos (CSAI-002: 10/7/3/0; CSAI-003: 6/6/4/4; CSAI-004: 7/5/5/3, na ordem TP/TN/FP/FN).

## 3. Análise das limitações de observabilidade

- RD-007 (negativo): falhas com metadado de conta incompleto. RD-005 (positivo) também apresenta essa lacuna. O diagnóstico `MISSING_FIELD/username` aparece nos dois. A informação faltante não comprova benignidade.
- RD-019 (negativo) e RD-017 (positivo): mesma estrutura observável de autenticação após normalização, deslocamento do tempo absoluto e renomeação consistente das origens e contas.
- RD-020 (negativo) e RD-018 (positivo): mesma equivalência segundo o mesmo método. A sequência inclui autenticação bem-sucedida e registros fora de ordem.

A equivalência foi verificada por tempos relativos, tipos de evento e relações de igualdade entre origem e conta, sobre os registros normalizados. Não significa igualdade byte a byte nem prova independência estatística. A natureza maliciosa ou legítima é anotada no cenário sintético, não inferível automaticamente desses padrões.

**Decisão:** preservar os alertas heurísticos que requerem validação humana. Não elevar ou reduzir limiares, não suprimir por login bem-sucedido ou metadado ausente, não usar identificadores, rótulos, descrições ou famílias como variáveis de classificação. Nenhuma mudança binária está justificada por esta revisão. A eventual alteração deverá apresentar evidência observável, testes próprios e comparação científica. Não afirmar aumento de precisão, recall ou redução de falsos positivos.

## 4. Correspondência entre anotações de qualidade e diagnósticos

Verificação executada nos 80 cenários de desenvolvimento (quatro regras). Cada anotação é uma ocorrência por cenário, confrontada com a existência do par código/campo; não é uma contagem de registros individuais.

| Anotação | Código / campo | Encontradas / anotadas |
|---|---|---:|
| exact_duplicate | EXACT_DUPLICATE / event_id | 16/16 |
| conflicting_event_id | CONFLICTING_EVENT_ID / event_id | 12/12 |
| out_of_order | OUT_OF_ORDER / timestamp | 6/6 |
| invalid_timestamp | INVALID_TIMESTAMP / timestamp | 4/4 |
| missing_username | MISSING_FIELD / username | 4/4 |
| blank_username | MISSING_FIELD / username | 2/2 |
| missing_src_ip | MISSING_FIELD / src_ip | 2/2 |
| missing_asset | MISSING_FIELD / asset | 4/4 |
| blank_asset | MISSING_FIELD / asset | 4/4 |
| conflicting_authorized | OT_AUTH_CONFLICT / authorized | 4/4 |
| missing_authorized | OT_AUTH_UNKNOWN / authorized | 2/2 |
| blank_authorized | OT_AUTH_UNKNOWN / authorized | 2/2 |
| invalid_authorized | OT_AUTH_UNKNOWN / authorized | 2/2 |
| null_authorized | OT_AUTH_UNKNOWN / authorized | 2/2 |
| **Total** | | **66/66** |

Além das anotações, foram observados 28 pares cenário/diagnóstico adicionais, todos `OUT_OF_ORDER/timestamp`. As anotações não são exaustivas, portanto não são classificados como falsos positivos de qualidade. Na CSAI-001, 18 de 20 cenários apresentaram pelo menos um diagnóstico; os diagnósticos não equivalem a um incidente. A correspondência de 66/66 não representa precisão/recall operacional do diagnóstico, nem mede a cobertura de todas as condições possíveis.

## 5. Testes e limites de execução

Novo arquivo: `tests/test_csai001_development.py` (15 casos pytest): dez positivos preservados, dois pares de equivalência, dois casos de informação de conta ausente e uma verificação das anotações dos 80 cenários.

Execução local isolada: Python 3.13.5; `python -m pytest -q`: **97 testes aprovados**, sendo 64 do módulo de qualidade, 18 de integração e 15 novos. Compilação do novo arquivo aprovada. A execução utilizou cópias reais dos dois módulos e substitutos mínimos para `src.version` (VERSION = 3.4.0) e `src.processing_trace` (record_step sem efeito). Não constitui execução integral do repositório, nem avaliação Bandit ou execução Python 3.11/3.12. O CI deverá confirmar os testes no ambiente real. Os identificadores de cenários são usados apenas nos testes.

## 6. Próximas decisões

Após os checks pré e pós-merge, revisar a CSAI-002 com as mesmas salvaguardas. O motor permanece offline-first e sem remediação automática. Nenhum cenário reservado deverá ser usado nos ajustes. Antes da avaliação comparativa, registrar os SHAs completos, congelar candidato e referência, verificar os hashes dos conjuntos reservados e os ambientes. A custódia independente e revisão externa permanecem pendentes. Os critérios de aceitação do protocolo continuam inalterados.

---

**CyberShield AI Community**  
*Intelligent Defense. Responsible AI. Trusted Governance.*
