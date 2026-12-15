# CyberShield AI — Resultados da avaliação experimental de Explainable AI

**Versão do documento:** 1.0.0  
**Data da revisão:** 15/12/2026  
**Etapa:** 11.3 — Explainable AI (XAI), desenvolvimento da v3.5.0  
**Método:** `reference_block_perturbation_v1`  
**Status:** avaliação diagnóstica sintética concluída; integração com a interface e revisão final de governança pendentes.

## 1. Resumo executivo

A avaliação investiga a fidelidade e a estabilidade da camada de explicabilidade do Isolation Forest experimental. O experimento reutiliza o modelo e o conjunto sintético congelados, sem reajuste de parâmetros, limiares ou regras de detecção.

As duas execuções manuais do GitHub Actions foram concluídas com sucesso. Os 240 casos receberam explicações e os 720 contrastes foram considerados válidos pelos critérios implementados. Não houve falhas nas verificações registradas. Os 240 scores e as 240 classificações coincidiram com a avaliação histórica; a diferença absoluta máxima dos scores foi zero nos relatórios observados.

A cobertura de suporte exato dos contrastes foi de 94,17% (678/720). Os 42 contrastes restantes pertencem à regra CSAI-002. Esse resultado delimita a representação da referência sintética e não implica erro matemático da explicação.

Os resultados demonstram consistência experimental, não eficácia operacional, precisão de detecção de 100% ou validação de utilidade para analistas SOC.

## 2. Proveniência e evidências

| Item | Registro |
|---|---|
| Protocolo | [XAI_PROTOCOL.md](XAI_PROTOCOL.md) |
| Modelo original | [src/anomaly.py](../src/anomaly.py) |
| Explicador | [src/explainability.py](../src/explainability.py) |
| Avaliador | [src/xai_evaluation.py](../src/xai_evaluation.py) |
| Workflow | [xai-evaluation.yml](../.github/workflows/xai-evaluation.yml) |
| Dataset congelado | [anomaly_evaluation_v1.0.0.json](../data/anomaly_evaluation_v1.0.0.json) |
| Baseline histórica do modelo | [anomaly_evaluation_v1.0.0.json](../reports/anomaly_evaluation_v1.0.0.json) |
| Baseline XAI publicada | [xai_evaluation_v1.0.0.json](../reports/xai_evaluation_v1.0.0.json) |
| Commit do experimento | `2280fcb4ab6f935bc123d37f78e733c299f0a62c` |
| Execução experimental 1 | [49381321588](https://github.com/Janice977/cybershield-ai/actions/runs/49381321588) — Success, 42 s |
| Execução experimental 2 | [49381430569](https://github.com/Janice977/cybershield-ai/actions/runs/49381430569) — Success, 59 s |
| Publicação da baseline | [PR #38](https://github.com/Janice977/cybershield-ai/pull/38), merge `ec2ffb7` |
| Verificação do arquivo baixado | 15/12/2026 — 290.118 bytes, 9.783 linhas, SHA-256 correspondente |

O campo `engine_version` é `3.4.0`, correspondente ao versionamento do motor registrado na execução, enquanto a funcionalidade XAI integra o desenvolvimento da v3.5.0. O commit do experimento foi informado ao avaliador pelo workflow, que verifica `git rev-parse HEAD` contra `GITHUB_SHA`. Esta revisão utilizou os artefatos fornecidos e o arquivo baixado do GitHub; não constitui atestação independente da infraestrutura remota.

## 3. Metodologia

A unidade de análise é um alerta produzido pelo motor de regras, não um evento bruto, incidente, ataque ou pessoa. O conjunto inclui 200 casos principais e 40 casos de desafio. Os rótulos contextuais históricos não são usados para reajustar o modelo ou selecionar a referência da explicação.

O Isolation Forest emprega 500 vetores sintéticos, 100 árvores, `contamination=0.1` e sementes 42. As cinco características, na ordem original, são `evidence_count`, `severity_high`, `rule_auth`, `rule_ot` e `rule_malware`.

A referência definida previamente no protocolo é `r = [2, 0, 1, 0, 0]`. Seu score no experimento foi `0.19872188844777788`. A referência deriva do gerador sintético e não representa um alerta operacional validado.

Para cada alerta, três contrastes independentes são calculados, sempre a partir do vetor original `x`:

| Bloco | Substituição hipotética |
|---|---|
| `evidence_count` | Substituir a contagem por 2 |
| `severity_high` | Substituir o indicador por 0 |
| `rule_category` | Substituir o bloco one-hot completo por `[1, 0, 0]` |

Os demais blocos permanecem fixos. A diferença assinada é `delta = score_hipotetico - score_original`. Um delta positivo indica menor atipicidade do vetor hipotético segundo o modelo; delta negativo indica maior atipicidade. Delta indistinguível de zero na tolerância adotada não prova irrelevância geral do bloco.

A classificação é obtida pela função `predict` do modelo. O avaliador usa tolerância absoluta de `1e-12` e tolerância relativa zero para as comparações numéricas. A análise não é SHAP, LIME, decomposição aditiva ou atribuição causal.

O suporte sintético indica coincidência exata de um vetor com pelo menos um dos 500 vetores reconstruídos do gerador original. Não mede probabilidade, confiança ou plausibilidade operacional.

## 4. Resultados globais

| Indicador | Resultado | Interpretação |
|---|---:|---|
| Cobertura de explicações | 240/240 (100%) | Explicação disponível para os casos históricos válidos |
| Casos sem falhas nas verificações | 240/240 (100%) | Critérios implementados satisfeitos |
| Contrastes válidos | 720/720 (100%) | Domínio e verificações matemáticas satisfeitos |
| Vetores observados com suporte exato | 212/240 (88,33%) | Coincidência com a referência sintética de treinamento |
| Contrastes com suporte exato | 678/720 (94,17%) | Coincidência com a referência sintética de treinamento |
| Contrastes sem suporte exato | 42/720 (5,83%) | Ausência de coincidência na amostra sintética |
| Mudanças hipotéticas de classificação | 324/720 (45%) | Sensibilidade à substituição do bloco |
| Contrastes com delta zero na tolerância | 150/720 (20,83%) | Sem variação detectável nesta comparação |
| Scores históricos correspondentes | 240/240 (100%) | Tolerância absoluta de 1e-12 |
| Classificações históricas correspondentes | 240/240 (100%) | Igualdade das decisões experimentais |
| Vetores distintos observados | 11 | Grupos de vetores idênticos no conjunto completo |
| Falhas registradas | 0 | `failed_checks` vazio |

O relatório registra `passed=true`, `files_unchanged=true` e `same_environment_no_regression=true`. O avaliador verifica a pontuação antes e depois das chamadas ao explicador, a decisão e a identidade da instância do modelo em cache. As verificações de arquivos são complementares a esses controles.

### 4.1. Resultados por grupo

| Grupo | Casos | Explicações | Contrastes válidos | Suporte exato | Mudanças de classe | Delta zero |
|---|---:|---:|---:|---:|---:|---:|
| Principal | 200 | 200 | 600/600 | 572/600 (95,33%) | 276 | 120 |
| Desafio | 40 | 40 | 120/120 | 106/120 (88,33%) | 48 | 30 |
| Total | 240 | 240 | 720/720 | 678/720 (94,17%) | 324 | 150 |

Os casos de desafio não devem ser tratados como uma amostra de ataques rotulados para cálculo de acurácia.

### 4.2. Resultados por regra

| Regra | Casos | Contrastes válidos | Suporte exato | Mudanças de classe | Delta zero |
|---|---:|---:|---:|---:|---:|
| CSAI-001 | 50 | 150/150 | 150/150 (100%) | 0 | 100 |
| CSAI-002 | 50 | 150/150 | 108/150 (72%) | 44 | 50 |
| CSAI-003 | 70 | 210/210 | 210/210 (100%) | 140 | 0 |
| CSAI-004 | 70 | 210/210 | 210/210 (100%) | 140 | 0 |
| Total | 240 | 720/720 | 678/720 (94,17%) | 324 | 150 |

A concentração dos 42 contrastes sem suporte em CSAI-002 indica uma limitação de representação da amostra sintética para os vetores avaliados. Também são dessa regra os 28 vetores observados sem suporte exato. Não se deve ajustar o modelo ou a referência com o objetivo de melhorar retrospectivamente esse indicador no mesmo conjunto congelado.

### 4.3. Resultados por bloco

Contagens recalculadas a partir dos 720 registros individuais do JSON publicado.

| Bloco | Contrastes válidos | Suporte exato | Mudanças de classe | Delta zero |
|---|---:|---:|---:|---:|
| Quantidade de evidências | 240/240 | 240/240 (100%) | 40 | 0 |
| Severidade | 240/240 | 226/240 (94,17%) | 144 | 50 |
| Categoria | 240/240 | 212/240 (88,33%) | 140 | 100 |

As mudanças hipotéticas de classificação não equivalem a correções de falsos positivos, mitigação de ataques ou melhoria da acurácia. Os blocos não são necessariamente independentes em termos estatísticos ou operacionais.

## 5. Reprodutibilidade e integridade

### 5.1. Comparação das execuções

Os dois ZIPs passaram pela verificação de CRC. Cada artefato contém dois relatórios JSON, `commit.txt`, `dependencies.txt`, `frozen-sha256.txt`, `source-sha256.txt`, `report-sha256.txt`, `integrity.txt` e `reproducibility.txt`.

| Execução | Plataforma registrada | Bytes por relatório | Igualdade dentro da execução |
|---|---|---:|---|
| 1 | Linux 7.0.0-1020-azure, x86_64, glibc 2.43 | 290.118 | Byte a byte |
| 2 | Linux 7.0.0-1018-aws, x86_64, glibc 2.43 | 290.116 | Byte a byte |

Em ambas: Python 3.12.16, NumPy 2.5.5, scikit-learn 1.10.0, SciPy 1.18.1, joblib 1.6.0 e threadpoolctl 3.8.0. As listas de dependências dos dois artefatos são idênticas.

A comparação estrutural dos JSONs das duas execuções identificou diferença exclusivamente em `environment.platform`. Os demais campos, incluindo todos os casos e contrastes, são iguais. Assim, houve reprodução dos resultados científicos nos dois ambientes observados, mas não identidade binária entre as execuções. Não se conclui equivalência universal entre sistemas ou versões de bibliotecas.

### 5.2. Identificadores SHA-256

| Arquivo ou evidência | SHA-256 |
|---|---|
| Dataset congelado | `f010aff653f4506b0d07acea5ad4878f353c93b4013ace813361f04bb9d67bc1` |
| Baseline histórica do Isolation Forest | `ec09770990a1ea3d4f24624ee578fbfb97102adfad4b10e725d700c7932c6346` |
| Código original do modelo | `2cb4e39e93325b61c57257965b25fdfeff66bc6e9bc095b90c48fb00ba2d337a` |
| Código do explicador | `85006a5f55f2138e421f840f1c67bdf042f61c4be6e9047ca2eadcbc970df932` |
| Código do avaliador XAI (manifesto) | `cb48137cae9250c4195ca4928fbec28ac80aa83f4fc8748638065fedb9be89fa` |
| Relatórios da execução 1 e baseline XAI baixada | `e6ba70a5f0f9265668f0564475f8175aabd3480b916659754c996e4d31d04958` |
| Relatórios da execução 2 | `a236529a89fde61a7181afc14fd1382691ef9fbfb877fb7a837d4d7feee53f90` |

Os hashes dos quatro relatórios XAI foram recalculados diretamente dos ZIPs. O arquivo baixado após o merge do PR #38 é idêntico aos dois relatórios da execução 1. Os hashes das cópias locais disponíveis do dataset, baseline histórica, modelo e explicador também coincidem com os manifestos.

Os arquivos `integrity.txt` registram `PASS: protected inputs unchanged.` nas duas execuções. Essa evidência documenta a verificação do workflow e não implica assinatura digital ou certificação externa. A identidade SHA-256 comprova correspondência de conteúdo aos arquivos comparados, não a validade científica de uma afirmação.

### 5.3. Reexecução sem substituir a baseline

No GitHub Actions, selecionar o workflow [Avaliação experimental de Explainable AI](https://github.com/Janice977/cybershield-ai/actions/workflows/xai-evaluation.yml) e executar manualmente na revisão pretendida. O workflow usa diretório temporário e retém os artefatos por 30 dias.

Alternativamente, a partir da raiz do repositório, com dependências instaladas:

```bash
python -m src.xai_evaluation \
  --dataset data/anomaly_evaluation_v1.0.0.json \
  --baseline reports/anomaly_evaluation_v1.0.0.json \
  --output reports/xai_evaluation_experiment_new.json
```

Escolher um caminho de saída inexistente para cada execução. O avaliador rejeita a sobrescrita de arquivos existentes e entradas protegidas. Não substituir a baseline publicada por uma execução nova. Registrar o commit efetivamente utilizado, o ambiente e os hashes. Preservar os ZIPs originais fora da retenção temporária do Actions para auditoria futura.

## 6. Critérios de aceitação e limites de evidência

| Critério do protocolo | Evidência disponível |
|---|---|
| XAI-01 a XAI-06 | Avaliador registra fidelidade, domínio, substituição por bloco, identidade e estabilidade; 240 casos sem falhas |
| XAI-07 | Entradas inválidas são objeto dos testes separados; não integram os 240 casos deste relatório |
| XAI-08 | Avaliador verifica sinalização de limitação da contagem nos alertas históricos; fronteiras exigem testes específicos |
| XAI-09 | Verificação de campos proibidos na saída própria da explicação; não constitui certificação de privacidade |
| XAI-10 | Não regressão no ambiente corrente, correspondência histórica e hashes preservados |
| XAI-11 | Serialização das explicações com rejeição de NaN/Infinity e verificação do esquema |
| XAI-12 | Avisos de limitação e revisão humana verificados estruturalmente; interpretação e comunicação na interface ainda exigem revisão |

Os PRs #35 e #36 e os respectivos workflows de testes foram aprovados, conforme registros do GitHub fornecidos. Esta revisão não reexecutou a suíte de testes nem auditou individualmente os logs de coleta. A aprovação do experimento não substitui esses testes nem a validação da interface.

## 7. Limitações científicas

A baseline histórica de classificação, descrita em [ANOMALY_EVALUATION_RESULTS.md](ANOMALY_EVALUATION_RESULTS.md), registrou acurácia de 50%, FPR de 76%, recall de 76%, F1 de aproximadamente 0,6032 e ROC-AUC de 0,5184 nos 200 casos principais. O teto empírico retrospectivo de 54% para classificação determinística com as cinco características é específico desse conjunto. A avaliação XAI não modifica esses resultados.

- O experimento é sintético e contém vetores repetidos; não demonstra generalização a redes, organizações ou incidentes reais.
- Fidelidade ao score não significa acerto na classificação contextual, nem utilidade comprovada para um analista.
- Os contrastes dependem da referência escolhida, não são aditivos nem estabelecem causalidade.
- Suporte exato na referência sintética não garante que um alerta hipotético seja produzível pelo motor de regras.
- Ausência de suporte não é uma medida de confiança ou de probabilidade de ataque.
- O experimento não mede tempo de triagem, redução de falsos positivos, qualidade das decisões humanas ou desempenho em produção.

## 8. Governança, privacidade e uso responsável

A explicação deve distinguir evidência observada, hipótese da regra, pontuação do modelo e contraste hipotético. Nenhuma substituição deve modificar alertas reais, alterar prioridade automaticamente ou acionar contenção. A decisão operacional permanece sob revisão humana.

A saída própria da XAI não deve expor entidades, IPs, usuários, eventos brutos ou conteúdo de logs. Identificadores estáveis ainda podem permitir associação a registros e exigem proteção. A verificação de ausência de determinados campos não comprova anonimização, conformidade legal integral ou segurança de todos os fluxos de dados.

A interface futura deverá comunicar o caráter experimental do score, a ausência de interpretação probabilística, a natureza hipotética dos contrastes e a falta de suporte exato quando aplicável. Uma explicação indisponível não pode ser substituída por valores fictícios.

## 9. Próximas entregas

1. Integrar a camada XAI ao Streamlit sem alterar scores, regras, severidades ou decisões originais.
2. Validar correspondência entre alerta e explicação, estados indisponíveis, linguagem de incerteza e exposição mínima de dados.
3. Atualizar documentação, Model Card e registro de riscos de acordo com a implementação efetiva.
4. Em estudo separado, investigar maior representação contextual, com novo conjunto de desenvolvimento e avaliação independente, sem otimização retrospectiva da baseline congelada.

## 10. Conclusão

O experimento satisfez os critérios automatizados previstos para os 240 alertas históricos e os 720 contrastes. Os resultados foram reproduzidos em quatro relatórios de dois ambientes observados e a baseline publicada preserva os bytes da primeira execução. As evidências sustentam a consistência da camada de explicabilidade experimental e a preservação da referência histórica nos testes realizados.

O CyberShield AI permanece uma ferramenta defensiva, educacional e experimental. A explicabilidade não constitui validação de eficácia operacional, probabilidade de ataque ou autorização para decisões autônomas.
