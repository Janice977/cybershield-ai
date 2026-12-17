# CyberShield AI — Revisão de desenvolvimento CSAI-002

**Versão:** 1.0.0  
**Data:** 17/12/2026  
**Etapa:** 11.4.26  
**Estado:** alteração candidata, ainda sem avaliação reservada.

## 1. Escopo e referências

Seguir [protocolo científico](RULE_IMPROVEMENT_PROTOCOL.md) e [contrato de implementação](RULE_IMPROVEMENT_IMPLEMENTATION_CONTRACT.md). A revisão CSAI-001 foi integrada no PR #53, commit abreviado `1267c2a`, conforme os workflows fornecidos. O motor local de referência corresponde à entrega diagnóstica do PR #52; a identidade integral da árvore remota não foi verificada.

| Cópia local | SHA-256 |
|---|---|
| Motor anterior à mudança | `d627d97af428eb71e74afffe552b8b3b15577abc0a85f8a4c730e18d4ad080d3` |
| Motor candidato | `daeb322c20e5c148aff433bf3af3ea2781ab4d475e75a7016e111407ba51fb70` |
| Dataset de desenvolvimento | `6df80a1651974c078cd0f2d997bdc3859b345e26f2a576b2a83145b4ed2292d8` |
| Contrato | `05769434a013be4e866971ded5eab334f94739200c93eb819d4fff8875513a21` |

Somente os conjuntos histórico (16) e de desenvolvimento (80) foram consultados. Os 160 testes reservados e 40 desafios não foram abertos nem executados. Parâmetros históricos preservados; unidade de classificação: presença de alerta da regra alvo por cenário.

## 2. Evidência e decisão técnica

O RD-024 apresenta uma conta declarada composta somente por whitespace. O motor anterior a contava como uma identidade distinta, em desacordo com o contrato de qualidade. A mudança exclui valores vazios ou compostos exclusivamente por whitespace da cardinalidade de contas da CSAI-002. O teste de whitespace não altera o texto de uma conta não vazia, não reescreve evidências nem modifica a normalização. A verificação de tipo evita contar valores não textuais em entradas já normalizadas. O problema mais amplo de coerção de valores não textuais na normalização permanece fora deste escopo.

RD-022 preserva o alerta apesar da informação em branco, pois há contas observadas suficientes. RD-024 mantém o diagnóstico de qualidade, mas deixa de emitir o alerta da CSAI-002. Isso não implica veredito de benignidade. Não são alterados os limiares, a janela, a severidade, a CSAI-001, a deduplicação ou as regras OT e malware.

RD-033/RD-035 e RD-034/RD-036 têm estruturas observáveis equivalentes (tempos relativos, tipos de evento e relações de igualdade de origens e contas), embora possuam rótulos opostos. Os dois falsos positivos restantes não podem ser resolvidos por essa informação. Não suprimir alertas por endereço compartilhado, sucesso de login ou ausência de metadados. Manter revisão humana e não utilizar rótulos, descrições, famílias ou identificadores de cenários como atributos do motor.

## 3. Resultados exploratórios

| CSAI-002 | Antes | Candidato |
|---|---:|---:|
| TP | 10 | 10 |
| TN | 7 | 8 |
| FP | 3 | 2 |
| FN | 0 | 0 |
| Accuracy | 85,00% | 90,00% |
| Precision | 76,92% | 83,33% |
| Recall | 100,00% | 100,00% |
| F1 | 86,96% | 90,91% |
| FPR | 30,00% | 20,00% |

| Desenvolvimento global | Antes | Candidato |
|---|---:|---:|
| TP/TN/FP/FN | 33/25/15/7 | 33/26/14/7 |
| Accuracy | 72,50% | 73,75% |
| Precision | 68,75% | 70,21% |
| Recall | 82,50% | 82,50% |
| F1 | 75,00% | 75,86% |
| FPR | 37,50% | 35,00% |

Não há alteração nas saídas completas dos 16 cenários históricos e de 79 cenários de desenvolvimento. Somente RD-024 teve mudança no snapshot (remoção do alerta alvo e respectiva triagem). Métricas de desenvolvimento não são estimativas independentes e não comprovam os critérios de aceitação reservados.

## 4. Regressão e rastreabilidade

A atualização de `tests/test_engine_event_quality.py` preserva o digest histórico e registra o digest original do desenvolvimento, o digest candidato e o digest dos 79 cenários não alterados. O snapshot original de RD-024 tem SHA-256 `1c24f2510b908f2cab067065766daded192a5474680cb3174e501bceb028b41c`. Método de digest: serialização canônica JSON com chaves ordenadas, ASCII, separadores compactos e datas ISO, conforme teste anterior. A alteração esperada no snapshot deve ser revisada explicitamente; a baseline histórica não é regravada.

`tests/test_csai002_development.py` adiciona 32 casos pytest, incluindo os 20 cenários alvo, dois pares de equivalência, dois casos de diagnóstico, cinco variações de whitespace, preservação de contas não vazias, evidência e CSAI-001, e contagem do conjunto.

Execução local isolada em Python 3.13.5: 97 testes aprovados antes da alteração; 129 aprovados depois (64 de qualidade, 18 de integração, 15 da CSAI-001 e 32 da CSAI-002). Compilação dos três arquivos Python aprovada. Foram usados substitutos mínimos de `src.version` (3.4.0) e `src.processing_trace` (sem efeitos). Não se trata da suíte integral do repositório. Bandit e Python 3.11/3.12 devem ser verificados pelo CI.

## 5. Limitações e próximos critérios

A correção é restrita à cardinalidade de contas não brancas. Não resolve identidade real, contas compartilhadas, telemetria incompleta, nem valores não textuais convertidos em strings na normalização. Cenários sintéticos não medem prevalência operacional. Não declarar superioridade científica até congelar candidato e referência completos, conferir a integridade dos reservados e executar a comparação prevista no protocolo. Não ajustar critérios com base no teste reservado. Manter supervisão humana, funcionamento offline e ausência de remediação automática.

---

**CyberShield AI Community**

*Intelligent Defense. Responsible AI. Trusted Governance.*
