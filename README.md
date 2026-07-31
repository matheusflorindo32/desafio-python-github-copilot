<div align="center">
<img src="https://capsule-render.vercel.app/api?type=rect&color=0:1a1a2e,50:16213e,100:0f3460&height=200&section=header&text=Laborat%C3%B3rio%20de%20Algoritmos&fontSize=42&fontColor=e94560&animation=fadeIn&fontAlignY=55&desc=Python%20%C2%B7%20Testes%20%C2%B7%20CI%20%C2%B7%20GitHub%20Copilot&descSize=18&descAlignY=75" alt="Laboratório de Algoritmos com Python e GitHub Copilot" />

  Laboratório de Algoritmos com Python e GitHub Copilot
<p align="center">
  <em>Uma coleção estruturada de algoritmos em Python — do básico ao avançado — com testes automatizados, integração contínua e desenvolvimento assistido por IA.</em>
</p>
<p align="center">
  <a href="https://www.python.org/">
    <img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white&style=for-the-badge" alt="Python 3.11+" />
  </a>
  <a href="https://github.com/matheusflorindo32/desafio-python-github-copilot/actions/workflows/tests.yml">
    <img src="https://img.shields.io/github/actions/workflow/status/matheusflorindo32/desafio-python-github-copilot/tests.yml?branch=main&label=CI&style=for-the-badge&logo=githubactions&logoColor=white&color=2088FF" alt="GitHub Actions" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/Licença-MIT-green.svg?style=for-the-badge&logo=open-source-initiative&logoColor=white" alt="Licença MIT" />
  </a>
</p>
<p align="center">
  <a href="https://docs.pytest.org/">
    <img src="https://img.shields.io/badge/pytest-32%20testes-0A9EDC?logo=pytest&logoColor=white&style=flat-square" alt="32 Testes" />
  </a>
  <a href="https://docs.astral.sh/ruff/">
    <img src="https://img.shields.io/badge/Ruff-lint%20%26%20format-261230?logo=ruff&logoColor=white&style=flat-square" alt="Ruff" />
  </a>
  <a href="https://github.com/matheusflorindo32/desafio-python-github-copilot/commits/main">
    <img src="https://img.shields.io/github/last-commit/matheusflorindo32/desafio-python-github-copilot?logo=git&style=flat-square&color=e94560" alt="Last Commit" />
  </a>
  <a href="https://github.com/matheusflorindo32/desafio-python-github-copilot">
    <img src="https://img.shields.io/github/repo-size/matheusflorindo32/desafio-python-github-copilot?logo=github&style=flat-square&color=0f3460" alt="Repo Size" />
  </a>
</p>
<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.11" />
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.12" />
  <img src="https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.13" />
</p>
<p align="center">
  <a href="#-sobre">Sobre</a> •
  <a href="#-stack">Stack</a> •
  <a href="#-funcionalidades">Funcionalidades</a> •
  <a href="#-arquitetura">Arquitetura</a> •
  <a href="#-execução-rápida">Execução</a> •
  <a href="#-testes">Testes</a> •
  <a href="#-integração-contínua">CI/CD</a> •
  <a href="#-github-copilot">Copilot</a> •
  <a href="#-roadmap">Roadmap</a>
</p>
</div>
📋 Sobre

Este repositório reúne 11 algoritmos em Python, organizados em três níveis de dificuldade — básico, intermediário e avançado. Cada algoritmo é uma função independente, com validação de entrada, documentação completa e testes automatizados.
O projeto foi construído como entrega do desafio da DIO "Resolvendo Códigos em Python com o GitHub Copilot", mas expandiu a proposta original ao adicionar uma interface de linha de comando interativa, 32 testes com pytest, lint com Ruff e integração contínua via GitHub Actions.
A inteligência artificial foi utilizada como assistente de análise, não como autora do código. Toda sugestão do GitHub Copilot passou por revisão humana antes de ser incorporada.
Em uma frase: se você quer ver como Python, testes, CI e revisão crítica de IA se combinam em um projeto educacional, este repositório é um exemplo funcional.

🛠️ Stack

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="pytest" />
  <img src="https://img.shields.io/badge/Ruff-261230?style=for-the-badge&logo=ruff&logoColor=white" alt="Ruff" />
  <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" alt="Git" />
  <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" />
  <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white" alt="GitHub Actions" />
</p>

Tecnologia	Versão	Papel

Python	3.11+	Linguagem principal; type hints nativos e desempenho moderno
pytest	≥8.3,<10	Framework de testes; parametrização e cobertura de casos extremos
pytest-cov	≥6,<8	Geração de relatórios de cobertura de código
Ruff	≥0.12,<1	Linter e formatador ultrarrápido; substitui flake8, black e isort
Git	—	Controle de versão com commits semânticos (Conventional Commits)
GitHub	—	Hospedagem do código, revisão de PR e rastreamento de mudanças
GitHub Actions	—	Integração contínua que valida cada alteração automaticamente
GitHub Copilot	—	Assistente de análise e sugestão; revisado criticamente pelo autor

✨ Funcionalidades

🎯 Algoritmos Implementados (11)
<table>
<tr>
<td width="33%" valign="top">
🟢 Nível Básico
✅ Verificador de Par/Ímpar — com rejeição de tipos inválidos
✅ Calculadora de Média — validação de notas negativas e >10
✅ Gerador de Tabuada — suporte a números negativos
</td>
<td width="33%" valign="top">
🟡 Nível Intermediário
✅ Verificador de Palíndromo — normaliza acentos e caixa alta
✅ Contador de Frequência — análise textual com normalização
✅ Segundo Maior Número — lista com repetições e negativos
✅ Validador de Senha — 5 critérios + relatório completo de falhas
</td>
<td width="33%" valign="top">
🔴 Nível Avançado
✅ Busca Binária — O(log n), valida ordenação prévia
✅ Ordenação — Bubble Sort (O(n²)) vs Eficiente (O(n log n))
✅ Sequência de Fibonacci — geração iterativa, rejeita negativos
✅ Analisador de Texto — estatísticas completas + palavra mais frequente
</td>
</tr>
</table>

🏆 Destaques Técnicos

Característica	Detalhe
🧪 Testes	32 testes automatizados com pytest, incluindo casos de borda
🔄 CI/CD	GitHub Actions com matriz Python 3.11 / 3.12 / 3.13
🎨 Qualidade	Lint e formatação com Ruff; type hints em todas as funções
💬 CLI	Menu interativo com recuperação de erros e 11 opções
📚 Documentação	Docstrings, decisões técnicas e processo com Copilot documentados
🔒 Licença	MIT — aberto para estudo, fork e contribuição
🏗️ Arquitetura

Estrutura de Diretórios

desafio-python-github-copilot/
├── 📁 .github/
│   └── 📁 workflows/
│       └── ⚙️ tests.yml              # CI: lint, formatação e testes
├── 📁 docs/
│   ├── 📄 decisoes-tecnicas.md      # Registro de escolhas de design
│   ├── 📄 evidencias.md             # Evidências do uso do GitHub Copilot
│   └── 📄 processo-com-copilot.md   # Descrição do processo de análise
├── 📁 src/
│   ├── 📁 basico/                    # Algoritmos fundamentais
│   │   ├── verificador_par.py
│   │   ├── calculadora_media.py
│   │   └── tabuada.py
│   ├── 📁 intermediario/             # Manipulação de strings e listas
│   │   ├── palindromo.py
│   │   ├── contador_frequencia.py
│   │   ├── segundo_maior.py
│   │   └── validador_senha.py
│   ├── 📁 avancado/                  # Algoritmos clássicos de computação
│   │   ├── busca_binaria.py
│   │   ├── ordenacao.py
│   │   ├── fibonacci.py
│   │   └── analisador_texto.py
│   ├── __init__.py
│   └── 💻 cli.py                     # Interface interativa de linha de comando
├── 📁 tests/
│   ├── test_basico.py                # 7 testes (paridade, média, tabuada)
│   ├── test_intermediario.py         # 7 testes (palíndromo, frequência, etc.)
│   ├── test_avancado.py              # 8 testes (busca, ordenação, Fibonacci)
│   └── test_cli.py                   # 2 testes (recuperação de erros)
├── 📄 CONTRIBUTING.md                # Guia de contribuição
├── 📄 ENTREGA-DIO.md                 # Checklist de entrega do desafio
├── 📄 LICENSE                        # Licença MIT
├── 📄 pyproject.toml                 # Configuração do projeto
├── 📄 requirements-dev.txt           # Dependências de desenvolvimento
└── 📄 README.md                      # Este documento

Fluxo de Desenvolvimento

flowchart LR
    subgraph Desenvolvimento
        A[👨‍💻 Dev] -->|git commit| B[📦 GitHub]
    end

    subgraph CI/CD
        B -->|push / PR| C[⚙️ GitHub Actions]
        C -->|matriz| D[🐍 Python 3.11]
        C -->|matriz| E[🐍 Python 3.12]
        C -->|matriz| F[🐍 Python 3.13]
    end

    subgraph Validação
        D --> G[🔍 Ruff + 🧪 pytest]
        E --> G
        F --> G
    end

    subgraph Resultado
        G -->|✅ pass| H[🚀 Código validado]
        G -->|❌ fail| I[⚠️ Feedback imediato]
        I --> A
    end

    style H fill:#0f3460,stroke:#e94560,stroke-width:2px,color:#fff
    style I fill:#1a1a2e,stroke:#e94560,stroke-width:2px,color:#fff
    
⚡️ Execução Rápida

<div style="background: #0f3460; border-left: 4px solid #e94560; padding: 16px; margin: 16px 0; border-radius: 4px;">
🚀 Comece em 30 segundos
# 1. Clone
git clone https://github.com/matheusflorindo32/desafio-python-github-copilot.git
cd desafio-python-github-copilot

# 2. Ambiente virtual
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 3. Dependências
python -m pip install -r requirements-dev.txt

# 4. Execute
python -m src.cli
</div>

💻 Exemplo de Uso

=== Laboratório de Algoritmos com Python e GitHub Copilot ===
1.  Verificar par ou ímpar
2.  Calcular média
3.  Gerar tabuada
4.  Verificar palíndromo
5.  Contar frequência de palavras
6.  Encontrar segundo maior número
7.  Validar senha
8.  Realizar busca binária
9.  Ordenar valores
10. Gerar Fibonacci
11. Analisar texto
0.  Sair

Escolha uma opção: 2
Notas separadas por vírgula: 8, 7.5, 9
Média: 8.17

Escolha uma opção: 7
Senha: Segura#1
Senha válida.

Escolha uma opção: 0
Até a próxima!
🧪 Testes
Comandos
# 🧪 Rodar todos os testes
python -m pytest

# 🔍 Verificar lint
python -m ruff check .

# 🎨 Verificar formatação
python -m ruff format --check .

# 📊 Cobertura (se configurado)
python -m pytest --cov=src --cov-report=html

# 🔧 Compilação de todos os módulos
python -m compileall src
O que é testado (32 testes)
Categoria	Casos Cobertos
Entradas válidas	Resultados esperados para todos os 11 algoritmos
Casos extremos	Listas vazias, zero, negativos, strings vazias
Tipos inválidos	Booleano no verificador de paridade, strings no calculador de média
Validação de senha	Senha fraca com relatório completo de 4 falhas
Ordenação	Comparação entre Bubble Sort e algoritmo eficiente
CLI	Recuperação de opção inválida e entrada inválida
Parametrização	Múltiplos casos por teste com @pytest.mark.parametrize
🔄 Integração Contínua
Pipeline GitHub Actions
A cada push ou pull_request, o pipeline executa automaticamente:
Etapa	Ferramenta	Descrição
1	actions/checkout	Checkout do código na branch
2	actions/setup-python	Setup da matriz Python 3.11 / 3.12 / 3.13
3	pip install	Instalação de pytest, pytest-cov, ruff
4	ruff check .	Verificação de lint em 27 arquivos
5	ruff format --check .	Verificação de formatação
6	pytest	Execução dos 32 testes em todas as versões
Status da CI
<p align="center">
  <a href="https://github.com/matheusflorindo32/desafio-python-github-copilot/actions/workflows/tests.yml">
    <img src="https://github.com/matheusflorindo32/desafio-python-github-copilot/actions/workflows/tests.yml/badge.svg" alt="CI Status" />
  </a>
</p>
6 verificações (3 versões × 2 jobs: lint + testes) — todas aprovadas na última execução.
🔗 Ver execuções do workflow (https://github.com/matheusflorindo32/desafio-python-github-copilot/actions/workflows/tests.yml)
🤖 GitHub Copilot
Como foi utilizado
O GitHub Copilot foi utilizado como assistente de análise, não como autor do código.
<div style="background: #1a1a2e; border-left: 4px solid #e94560; padding: 16px; margin: 16px 0; border-radius: 4px;">
🔒 Princípio adotado: Inteligência artificial auxilia, mas não substitui revisão humana.
</div>
Processo (6 etapas)
flowchart LR
    A[🔍 Auditoria<br/>do repositório] --> B[💡 Sugestões<br/>do Copilot]
    B --> C[🧠 Revisão<br/>humana crítica]
    C --> D{✅ Aceitar?}
    D -->|Sim| E[🔧 Implementação<br/>via PR #1]
    D -->|Não| F[❌ Descarte<br/>ou correção]
    E --> G[✅ Validação<br/>no CI]
    F --> A
    G --> H[📋 Documentação<br/>do processo]

    style E fill:#0f3460,stroke:#e94560,color:#fff
    style F fill:#1a1a2e,stroke:#e94560,color:#fff
Decisões de Aceite/Rejeição
Sugestão	Status	Motivo
Matriz Python 3.11–3.13 no CI	✅ Aceita	Baixo risco, benefício mensurável de compatibilidade
Modo não interativo com argparse	⏸️ Adiada	Ampliaria escopo além do desafio educacional
Ruff target-version como lista	❌ Rejeitada	Tecnicamente incorreto; Ruff espera string única
Evidências
📄 docs/processo-com-copilot.md — descrição completa do processo
📄 docs/evidencias.md — registros de uso
🔗 Pull Request #1 — Matriz Python (https://github.com/matheusflorindo32/desafio-python-github-copilot/pull/1)
🔗 GitHub Actions — Histórico (https://github.com/matheusflorindo32/desafio-python-github-copilot/actions/workflows/tests.yml)
🎯 Critérios do Desafio DIO
Critério	Status	Evidência
Reprodução ou aperfeiçoamento	✅	Expansão de algoritmos + CLI + testes + CI
Aplicação prática	✅	Algoritmos executáveis via terminal com validação real
Documentação das decisões	✅	docs/decisoes-tecnicas.md
Uso do GitHub	✅	Repo público, issues habilitadas, commits organizados
Código-fonte publicado	✅	src/ com estrutura modular e type hints
README detalhado	✅	Este documento
Arquivos complementares	✅	docs/, tests/, CONTRIBUTING.md, LICENSE, CI
🚀 Melhorias vs Proposta Original
#	Melhoria	Impacto
1	Organização por níveis (básico/intermediário/avançado)	Clareza didática
2	11 algoritmos (expansão além da proposta base)	Abrangência
3	Funções puras e reutilizáveis	Testabilidade
4	Type hints em todo o código	Documentação viva
5	Docstrings completas	Contratos claros
6	Validação de entradas com exceções	Robustez
7	Análise de complexidade (Big O)	Profundidade técnica
8	CLI interativa resiliente	Experiência do usuário
9	32 testes com pytest	Qualidade e confiança
10	Ruff (lint + format)	Consistência de código
11	GitHub Actions CI	Validação contínua
12	Documentação técnica completa	Manutenibilidade
13	Conventional Commits	Histórico legível
14	Pull Request #1 com revisão	Colaboração estruturada
🎓 Aprendizados
Decomposição — Problemas complexos se resolvem com funções pequenas e testáveis.
Contratos — Type hints + docstrings previnem bugs antes deles acontecerem.
Casos extremos — Testar vazio, zero, negativo e tipo incorreto é não negociável.
Parametrização — @pytest.mark.parametrize elimina repetição e aumenta cobertura.
Commits semânticos — feat:, test:, docs:, ci: tornam o histórico autodocumentado.
Branches — Mudanças isoladas via PR permitem revisão e rollback seguros.
Matriz de CI — Testar em múltiplas versões de Python evita surpresas em produção.
Revisão crítica de IA — Nem toda sugestão do Copilot é tecnicamente correta.
Documentação como produto — README e docs são parte do deliverable, não afterthought.
⚠️ Limitações Atuais
<div style="background: #1a1a2e; border-left: 4px solid #e94560; padding: 16px; margin: 16px 0; border-radius: 4px;">
O projeto está estável e completo para os objetivos educacionais do desafio DIO. As limitações abaixo são oportunidades conscientemente adiadas, não falhas.
</div>
Limitação	Contexto
CLI exclusivamente interativa	Modo não interativo com argparse foi analisado e adiado para manter escopo focado
Sem testes de propriedade	hypothesis não foi adotado para evitar complexidade no projeto educacional
Sem internacionalização	Mensagens da CLI estão apenas em português
Documentação estática	Docs em Markdown; site navegável (MkDocs/Sphinx) não foi priorizado
🗺️ Roadmap
Próximos Passos
Modo CLI não interativo — python -m src.cli --algoritmo fibonacci --entrada 10
Testes de propriedade — Integração com hypothesis para geração de entradas aleatórias
Internacionalização (i18n) — Suporte a português, inglês e espanhol
Documentação navegável — Publicação com MkDocs ou Sphinx
Novos algoritmos — Grafos, programação dinâmica, árvores
Benchmarks de desempenho — Comparação temporal entre algoritmos
Containerização — Dockerfile para execução em qualquer ambiente
👤 Autor
<p align="center">
  <strong>Matheus Florindo de Deus</strong>
</p>
<p align="center">
  <a href="https://github.com/matheusflorindo32">
    <img src="https://img.shields.io/badge/GitHub-matheusflorindo32-181717?logo=github&style=for-the-badge" alt="GitHub" />
  </a>
</p>
🤝 Contribuição
Contribuições são bem-vindas! Consulte o guia em CONTRIBUTING.md para:
Fluxo de trabalho (fork → branch → PR)
Padrão de commits (Conventional Commits)
Requisitos de qualidade (Ruff + pytest passando)
