# 🛡️ CyberShield AI v3.4.0 — Community

## Security, Governance & Quality Foundation

**Open Source Cybersecurity | Responsible AI | DevSecOps | GRC | Scientific Reproducibility**

![Python](https://img.shields.io/badge/Python-3.11%20%7C%203.12-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Version](https://img.shields.io/badge/Version-3.4.0-blue)
![Status](https://img.shields.io/badge/Status-Experimental-orange)
![Bandit](https://github.com/Janice977/cybershield-ai/actions/workflows/bandit.yml/badge.svg)
![Evaluation](https://github.com/Janice977/cybershield-ai/actions/workflows/evaluation.yml/badge.svg)
![Dependency Audit](https://github.com/Janice977/cybershield-ai/actions/workflows/dependency-audit.yml/badge.svg)

[Workflows e testes automatizados — GitHub Actions](https://github.com/Janice977/cybershield-ai/actions)

Os badges dos workflows refletem o estado informado pelo GitHub Actions;
as evidências de lançamento abaixo identificam as execuções verificadas.

**Versão 3.4.0 publicada oficialmente em 11/12/2026.**

- [Release oficial v3.4.0](https://github.com/Janice977/cybershield-ai/releases/tag/v3.4.0)
- [Tag v3.4.0](https://github.com/Janice977/cybershield-ai/tree/v3.4.0)
- [Commit de lançamento `b02dc4b`](https://github.com/Janice977/cybershield-ai/commit/b02dc4b1d176ad7d0995f4b14982a2fe98b56705), com assinatura verificada pelo GitHub.
- [Todas as Releases](https://github.com/Janice977/cybershield-ai/releases)

A publicação oficial não implica prontidão para uso em produção.

## 🌐 Sobre o projeto

O CyberShield AI Community é um projeto open source
desenvolvido em Python para apoiar a análise defensiva
de eventos de segurança, a correlação de alertas,
a triagem SOC e a pesquisa experimental em inteligência
artificial aplicada à cibersegurança.

O projeto integra fundamentos de:

- Segurança da Informação.
- Segurança Cibernética.
- Blue Team e operações SOC.
- Inteligência Artificial.
- DevSecOps.
- Governança de Tecnologia da Informação.
- Gestão de Riscos.
- Privacidade e Proteção de Dados.
- Metodologia científica.
- Desenvolvimento responsável de software.

A iniciativa possui finalidade educacional, experimental,
defensiva e colaborativa.

## 🚀 Demonstração online

Acesse o CyberShield AI Community:

[Aplicação Streamlit](https://cybershield-ai-community.streamlit.app/)

A demonstração pública utiliza dados sintéticos.

Nenhum alerta apresentado confirma, isoladamente,
a ocorrência de um ataque ou incidente de segurança.

Não envie dados pessoais, credenciais, informações
confidenciais ou registros corporativos ao ambiente público.

A demonstração v3.4.0 foi conferida em 11/12/2026 após a publicação.
Na ocasião, foram observados o novo versionamento, as seções de
governança e avaliação científica e o funcionamento do processamento
de dados sintéticos. A versão exibida em acessos posteriores depende
do estado da implantação.

## 🆕 Versão 3.4.0

### Security, Governance & Quality Foundation

Esta versão consolida melhorias relacionadas à qualidade
do código, segurança, avaliação científica, rastreabilidade
e governança de inteligência artificial.

Principais entregas:

- Identificadores determinísticos de alertas com SHA-256.
- Testes de correlação de eventos.
- Deduplicação conservadora de registros.
- Contabilização de eventos válidos, inválidos e duplicados.
- Histórico das etapas de processamento.
- Métricas de avaliação do motor de regras.
- Dataset sintético rotulado e versionado.
- Geração reproduzível de relatórios científicos.
- Automação da avaliação pelo GitHub Actions.
- Preservação da baseline experimental.
- Análise estática de segurança com Bandit.
- Atualização das GitHub Actions para versões que utilizam Node.js 24.
- Model Card do Isolation Forest.
- Matriz de gestão de riscos.
- Política de Inteligência Artificial Responsável.
- Seções de governança, privacidade e avaliação experimental na interface Streamlit.
- Versionamento centralizado em `src/version.py` e atualização do teste de versão.

Consulte o [CHANGELOG](CHANGELOG.md) para o histórico completo das alterações.

## 🔐 Funcionalidades

- Detecção de possíveis ataques de força bruta.
- Detecção de possíveis ataques de pulverização de senhas.
- Identificação de alterações suspeitas em ambientes OT.
- Análise de eventos de malware informados na telemetria.
- Normalização e validação de eventos.
- Correlação temporal de eventos de autenticação.
- Deduplicação segura de registros.
- Identificadores estáveis de alertas.
- Orientações defensivas para triagem SOC N1.
- Pontuação experimental de anomalias.
- Painel interativo desenvolvido em Streamlit.
- Histórico de processamento.
- Exportação de relatórios JSON.
- Avaliação científica automatizada.

## 🏗️ Arquitetura

```mermaid
flowchart TD
    A[Eventos sinteticos ou autorizados] --> B[Leitura e validacao]
    B --> C[Normalizacao e deduplicacao]
    C --> D[Motor de regras]
    D --> E[Alertas de seguranca]
    E --> F[Isolation Forest experimental]
    E --> G[Orientacoes de triagem]
    F --> H[Dashboard e relatorios]
    G --> H
    H --> I[Revisao humana]
```

A inteligência artificial atua sobre alertas previamente
produzidos pelo motor de regras.

O sistema não realiza bloqueios automáticos nem executa
intervenções autônomas em equipamentos ou infraestruturas.

## 🛡️ Motor de detecção

| Regra | Finalidade |
|---|---|
| CSAI-001 | Possível força bruta |
| CSAI-002 | Possível pulverização de senhas |
| CSAI-003 | Alteração suspeita de parâmetro OT |
| CSAI-004 | Evento de malware informado |

As regras utilizam heurísticas defensivas e informações
presentes nos eventos recebidos.

A regra de malware processa notificações existentes
na telemetria. Não realiza análise independente de
arquivos maliciosos.

Os alertas exigem investigação contextual e revisão humana.

## 🤖 Inteligência Artificial

O CyberShield AI utiliza um modelo experimental
Isolation Forest para pontuação de anomalias em alertas.

| Configuração | Valor |
|---|---|
| Algoritmo | Isolation Forest |
| Aprendizagem | Não supervisionada |
| Dados de referência | 500 vetores sintéticos |
| Número de árvores | 100 |
| Características | 5 |
| Contamination | 0.1 |
| Random state | 42 |
| Estado | Experimental |

Características utilizadas:

- Quantidade de evidências.
- Indicador de severidade alta.
- Categoria de autenticação.
- Categoria de segurança OT.
- Categoria de eventos de malware.

A pontuação experimental:

- Não representa probabilidade de ataque.
- Não confirma comprometimento.
- Não substitui a investigação humana.
- Não constitui medida calibrada de risco.

O modelo ainda não possui avaliação independente
de desempenho em dados operacionais representativos.

Consulte:

[Model Card — Isolation Forest](docs/MODEL_CARD.md)

## 🔬 Avaliação científica

O projeto disponibiliza uma metodologia reproduzível
de avaliação experimental do motor de regras.

### Dataset experimental v1.0.0

| Indicador | Resultado |
|---|---:|
| Cenários sintéticos | 16 |
| Eventos sintéticos | 36 |
| Regras avaliadas | 4 |
| Cenários positivos | 8 |
| Cenários negativos | 8 |

### Matriz de confusão

| Referência | Detectado | Não detectado |
|---|---:|---:|
| Positivo | TP = 4 | FN = 4 |
| Negativo | FP = 4 | TN = 4 |

### Comparação com a baseline histórica

| Métrica | v3.3.0 | v3.4.0 |
|---|---:|---:|
| Verdadeiros positivos | 4 | 4 |
| Verdadeiros negativos | 4 | 4 |
| Falsos positivos | 4 | 4 |
| Falsos negativos | 4 | 4 |
| Accuracy | 50% | 50% |
| Precision | 50% | 50% |
| Recall | 50% | 50% |
| F1-Score | 50% | 50% |
| Taxa de falsos positivos | 50% | 50% |
| Taxa de falsos negativos | 50% | 50% |

A baseline original do motor v3.3.0 permanece preservada.
A avaliação #28 do PR #24, com o motor v3.4.0, manteve os resultados
experimentais dos 16 cenários e das quatro regras.
A comparação dos relatórios recebidos confirmou identidade byte a byte
após normalizar exclusivamente o campo `engine_version` em memória.
Essa comparação não corresponde a uma nova execução independente do motor.

O dataset utilizado manteve o SHA-256:

```text
21a649fece5acdd931d4170c758d957140d4fb8d8e0d6a07a83d0fe787597c37
```

Parâmetros: janela de 10 minutos, limiar de 5 falhas e 4 contas por origem.
A unidade de avaliação é o cenário e sua respectiva regra-alvo.

A base foi intencionalmente construída com conhecimento das regras,
incluindo cenários desafiadores, telemetria incompleta, atividades
legítimas semelhantes a ataques e informações incorretas.
Não constitui uma amostra independente ou representativa de ambientes reais.

Os resultados não representam estimativas de eficácia
em ambientes reais.

A avaliação contempla a regra-alvo de cada cenário, não o desempenho
do Isolation Forest nem todos os efeitos entre regras.

O projeto preserva os resultados experimentais,
inclusive erros e limitações, para orientar melhorias
futuras com transparência.

### Reprodutibilidade

A partir da raiz do repositório:

```bash
python -m src.evaluation_report
```

O relatório será gerado em:

```text
reports/evaluation_results.json
```

A automação científica gera relatórios e compara
duas execuções no mesmo ambiente.

O relatório registra o SHA-256 do dataset utilizado.

Documentos e evidências:

- [Metodologia científica](docs/EVALUATION.md)
- [Dataset experimental](data/evaluation_scenarios.json)
- [Baseline científica v1.0.0](reports/evaluation_baseline_v1.0.0.json)
- [Workflow de avaliação](.github/workflows/evaluation.yml)

## ⚙️ DevSecOps e qualidade de software

O CyberShield AI integra controles automatizados
de segurança e qualidade ao processo de desenvolvimento.

| Controle | Finalidade |
|---|---|
| Pytest | Validação funcional do código |
| Bandit SAST | Análise estática de segurança |
| Pip-audit | Auditoria de vulnerabilidades em dependências |
| GitHub Actions | Integração contínua |
| SHA-256 | Identificação determinística e verificação de integridade |
| Avaliação automatizada | Reprodutibilidade científica |
| Pull requests | Revisão e rastreabilidade de alterações |

### Evidências técnicas de lançamento

Resultados históricos registrados em 10/12/2026:

| Verificação | Resultado |
|---|---|
| Python 3.11 | 70 testes aprovados |
| Python 3.12 | 70 testes aprovados |
| Total de execuções de testes | 140 |
| Falhas nos testes | 0 |
| Bandit: ocorrências LOW | 0 |
| Bandit: ocorrências MEDIUM | 0 |
| Bandit: ocorrências HIGH | 0 |
| Bandit: erros de análise | 0 |

Referência técnica:

- Commit: c92c106
- Workflow de testes: execução #59
- Workflow Bandit: execução #14

As 140 execuções correspondem a 70 testes executados em duas versões
do Python, e não a 140 testes distintos.

Em 11/12/2026, o [PR #24](https://github.com/Janice977/cybershield-ai/pull/24)
apresentou quatro checks aprovados após o commit `ed8a50c` e novamente
no commit final `83f6ab1`, sem conflitos com a branch main.

| Controle pré-lançamento | Resultado registrado |
|---|---|
| Testes Python 3.11 | Aprovado |
| Testes Python 3.12 | Aprovado |
| Bandit SAST | Aprovado |
| Avaliação científica | Aprovado |
| Auditoria manual de dependências #9 | Aprovado |

A [auditoria #9](https://github.com/Janice977/cybershield-ai/actions/runs/48845927951)
foi executada na branch `release/v3.4.0`, no commit `3bc9037`, com o comando
`python -m pip_audit -r requirements.txt` e retornou:

```text
No known vulnerabilities found
```

O resultado se limita às dependências examinadas, ao ambiente e ao momento
da execução. As alterações documentais posteriores não constituem nova auditoria.

Após a integração do PR #24, os seguintes workflows foram aprovados
em 11/12/2026 no commit de lançamento `b02dc4b`:

| Workflow | Execução | Resultado |
|---|---:|---|
| Testes Python 3.11 e 3.12 | 73 | Aprovado |
| Bandit SAST | 28 | Aprovado |
| Avaliação científica | 34 | Aprovado |

[Histórico das execuções da branch main](https://github.com/Janice977/cybershield-ai/actions?query=branch%3Amain).

A auditoria de dependências acima é pré-merge, não uma nova execução
no commit de lançamento.

Os resultados do Bandit referem-se ao escopo
src/ e app.py na execução indicada.

A aprovação dos testes não representa cobertura
integral do código nem comprovação de eficácia
contra todas as ameaças.

A ausência de ocorrências no Bandit não garante
ausência absoluta de vulnerabilidades.

## 📋 Histórico de processamento

A aplicação registra as etapas efetivamente executadas
durante o processamento dos dados.

Na demonstração sintética validada da versão 3.4.0:

1. Leitura dos registros.
2. Validação dos eventos.
3. Detecção.
4. Avaliação da regra CSAI-001.
5. Avaliação da regra CSAI-002.
6. Avaliação da regra CSAI-003.
7. Avaliação da regra CSAI-004.
8. Consolidação dos resultados.
9. Pontuação experimental de IA.
10. Orientações de triagem.
11. Geração do relatório.

O histórico apresenta contagens agregadas e pode
ser exportado em formato JSON.

Não representa monitoramento em tempo real,
integração com SIEM ou comunicação com APIs externas.

O histórico não inclui endereços IP, nomes de contas
ou conteúdo bruto dos eventos.

Entretanto, os relatórios completos de alertas podem
conter identificadores provenientes dos dados de entrada.

## 📊 Demonstração funcional

Resultados observados na demonstração Streamlit v3.4.0 em 11/12/2026,
após a publicação oficial. As contagens abaixo são consistentes com
as observadas anteriormente na demonstração v3.3.0.

| Indicador | Resultado |
|---|---:|
| Eventos válidos | 12 |
| Eventos inválidos | 0 |
| Eventos duplicados | 0 |
| Alertas gerados | 4 |
| Alertas de severidade alta | 3 |
| Alertas de severidade média | 1 |
| Alertas pontuados pela IA (contagem no histórico) | 4 |
| Anomalias experimentais (contagem no histórico) | 2 |
| Orientações de triagem | 4 |
| Etapas registradas | 11 |

### Conferência das exportações JSON

Os arquivos `cybershield_v340_historico.json` e
`cybershield_v340_relatorio.json`, exportados na demonstração, foram
conferidos: ambos identificam a versão 3.4.0 e apresentam contagens
consistentes de alertas, severidades e orientações de triagem.

O histórico identifica a origem como `synthetic_demo`, registra 11 etapas
e declara `realtime: false` e `external_api: false`.

O relatório completo contém os alertas do motor de regras, seus
identificadores, evidências e orientações de triagem. Não inclui as
pontuações individuais do Isolation Forest. O histórico registra apenas
as contagens agregadas da IA. O campo de origem do relatório completo é
genérico; sua identificação explícita como demonstração sintética poderá
ser aprimorada em versão futura.

A demonstração confirma o funcionamento dos recursos observados, não a
eficácia operacional em produção. A conferência dos arquivos não equivale
à reexecução independente do modelo ou do motor de detecção.

## 🏛️ Governança, Riscos e Compliance

O CyberShield AI incorpora práticas documentadas
de governança e desenvolvimento responsável.

### Governança de IA

- Transparência.
- Explicabilidade.
- Segurança e robustez.
- Privacidade.
- Supervisão humana.
- Prestação de contas.
- Reconhecimento das limitações.
- Melhoria contínua.

### Gestão de riscos

A matriz preliminar contempla 20 riscos identificados
e 20 controles registrados, distribuídos entre:

- Cibersegurança.
- Inteligência Artificial.
- Privacidade.
- Operações.
- Governança.

Os riscos residuais permanecem pendentes de avaliação.

### Documentação

| Documento | Finalidade |
|---|---|
| [Model Card](docs/MODEL_CARD.md) | Transparência e limitações da IA |
| [Risk Matrix](docs/RISK_MATRIX.md) | Gestão de riscos |
| [Responsible AI Policy](docs/RESPONSIBLE_AI_POLICY.md) | Governança de IA responsável |
| [Scientific Evaluation](docs/EVALUATION.md) | Metodologia experimental |
| [Master Plan](MASTER_PLAN.md) | Planejamento estratégico |
| [Roadmap](docs/ROADMAP.md) | Evolução tecnológica |
| [CHANGELOG](CHANGELOG.md) | Histórico de versões e evidências |
| [Security Policy](SECURITY.md) | Comunicação de vulnerabilidades |

A documentação não constitui certificação ISO,
auditoria independente ou declaração formal
de conformidade com a LGPD.

## 🔒 Segurança e privacidade

O projeto possui finalidade exclusivamente
defensiva, educacional e experimental.

A utilização de dados reais em ambientes privados
depende de autorização adequada, finalidade legítima
e observância da legislação aplicável.

Não publique:

- Dados pessoais.
- Credenciais.
- Tokens de acesso.
- Registros confidenciais.
- Evidências de incidentes reais.
- Informações de infraestruturas críticas.

A supervisão humana é um requisito de governança
e não deve ser confundida com um mecanismo técnico
obrigatório de aprovação implementado pelo modelo.

## 📁 Controles de upload

A demonstração pública mantém os uploads desabilitados
por padrão. Em 11/12/2026, a mantenedora verificou visualmente que a
interface pública não oferecia opção de upload de arquivos CSV ou JSON.
Essa conferência não equivale a um teste completo dos mecanismos de
segurança do upload.

Para habilitar uploads exclusivamente em uma instalação
privada e controlada, o operador precisa definir todas
as seguintes variáveis:

```text
CYBERSHIELD_DEPLOYMENT_MODE=private
CYBERSHIELD_ENABLE_UPLOADS=1
CYBERSHIELD_PUBLIC_DEMO=0
```

Não habilite uploads no Streamlit Community Cloud.

Essa configuração não substitui:

- Autenticação.
- Controle de acesso.
- Isolamento.
- Proteção de dados.
- Avaliação de segurança.
- Gestão de riscos.

## 💻 Instalação local

Clone o repositório:

```bash
git clone https://github.com/Janice977/cybershield-ai.git
cd cybershield-ai
```

Crie um ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente no Linux ou macOS:

```bash
source .venv/bin/activate
```

No Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

Execute a aplicação:

```bash
streamlit run app.py
```

Utilize dados sintéticos para experimentação.

## 🧪 Executar os testes

No ambiente virtual, instale o Pytest se ainda não estiver disponível:

```bash
python -m pip install pytest
python -m pytest -q
```

### Análise estática de segurança

```bash
python -m pip install bandit==1.9.4
bandit -r src app.py --ignore-nosec
```

### Auditoria de dependências

```bash
python -m pip install pip-audit
python -m pip_audit -r requirements.txt
```

A análise de dependências possui execução semanal,
manual e em pull requests que alterem os arquivos
especificados no workflow.

Intervalos de versões das dependências não garantem
reprodução bit a bit entre diferentes ambientes.

## 📂 Estrutura principal

```text
cybershield-ai/
├── .github/
│   └── workflows/
├── data/
├── docs/
│   ├── EVALUATION.md
│   ├── MODEL_CARD.md
│   ├── RISK_MATRIX.md
│   ├── RESPONSIBLE_AI_POLICY.md
│   └── ROADMAP.md
├── reports/
│   └── evaluation_baseline_v1.0.0.json
├── src/
├── tests/
├── app.py
├── requirements.txt
├── MASTER_PLAN.md
├── README.md
├── CHANGELOG.md
├── SECURITY.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
└── LICENSE
```

## 📓 Google Colab

O repositório disponibiliza notebooks para demonstrações
e experimentos educacionais.

Os notebooks das versões anteriores permanecem disponíveis
para consulta histórica e reprodução dos experimentos.

Esses notebooks não necessariamente representam
a implementação mais recente do projeto.

## 🗺️ Roadmap tecnológico

O desenvolvimento futuro poderá contemplar:

- Ampliação dos datasets experimentais.
- Redução de falsos positivos e negativos.
- Enriquecimento contextual dos alertas.
- Avaliação independente do Isolation Forest.
- Técnicas adicionais de explicabilidade.
- Estudo da exportação de pontuações individuais da IA, explicações
  e identificação explícita da origem dos dados nos relatórios JSON.
- Monitoramento de model drift.
- Gestão local de casos.
- Aprimoramento dos controles de privacidade.
- Avaliação de riscos residuais.
- Integrações defensivas futuras.

Consulte:

- [Plano Diretor Estratégico 2027–2030](MASTER_PLAN.md)
- [Roadmap tecnológico](docs/ROADMAP.md)
- [Histórico de alterações](CHANGELOG.md)

## 🤝 Contribua com o projeto

Convidamos estudantes, pesquisadores, desenvolvedores
e profissionais de cibersegurança a contribuir com:

- Desenvolvimento Python.
- Segurança defensiva.
- Blue Team e SOC.
- Inteligência Artificial.
- Ciência de Dados.
- DevSecOps.
- Testes automatizados.
- Governança de TI.
- Privacidade e proteção de dados.
- Gestão de riscos.
- Documentação científica.

Consulte:

- [Contributing Guidelines](CONTRIBUTING.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)
- [Security Policy](SECURITY.md)

Participe por meio das abas:

- Issues
- Pull Requests
- Discussions

Vulnerabilidades devem ser comunicadas conforme
a política de segurança do projeto.

## ⚠️ Limitações

O CyberShield AI não é:

- Um SIEM corporativo validado.
- Um antivírus.
- Um sistema autônomo de resposta a incidentes.
- Uma solução de monitoramento em tempo real.
- Um mecanismo de controle industrial.
- Uma ferramenta de confirmação automática de ataques.
- Um substituto de analistas SOC ou profissionais de segurança.

O projeto não foi validado para proteção de ambientes
críticos de produção.

## 👩‍💻 Autoria

**Janice Lira dos Santos**

Criadora e mantenedora do CyberShield AI Community.

Áreas de atuação e interesse:

- Segurança e Defesa Cibernética.
- Segurança da Informação.
- Inteligência Artificial aplicada à Cibersegurança.
- Governança de TI.
- Gestão de Riscos.
- Privacidade e Proteção de Dados.

GitHub:

https://github.com/Janice977

## 📜 Licença

Distribuído sob a licença MIT.

Consulte o arquivo [LICENSE](LICENSE).

---

**CyberShield AI Community**

**Tecnologia aberta, inteligência coletiva e
cibersegurança para todos.**

Open Source Cybersecurity & Responsible AI.

Security • Governance • Research • Quality • Innovation
