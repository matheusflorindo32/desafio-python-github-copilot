<div align="center">

[English](README.md) | **Português do Brasil**

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1020,45:172554,100:2563EB&height=220&section=header&text=Laborat%C3%B3rio%20de%20Algoritmos&fontSize=42&fontColor=FFFFFF&animation=fadeIn&fontAlignY=38&desc=Python%20%E2%80%A2%20Testes%20%E2%80%A2%20Integra%C3%A7%C3%A3o%20Cont%C3%ADnua%20%E2%80%A2%20GitHub%20Copilot&descSize=17&descAlignY=58" alt="Banner do Laboratório de Algoritmos com Python e GitHub Copilot" />

<h1>Laboratório de Algoritmos com Python e GitHub Copilot</h1>

<p>
  Uma implementação educacional organizada do básico ao avançado, com
  <strong>testes automatizados</strong>, <strong>qualidade de código</strong>,
  <strong>integração contínua</strong> e uso responsável de inteligência artificial.
</p>

<p>
  <a href="https://www.python.org/">
    <img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.11 ou superior" />
  </a>
  <a href="https://github.com/matheusflorindo32/desafio-python-github-copilot/actions/workflows/tests.yml">
    <img src="https://github.com/matheusflorindo32/desafio-python-github-copilot/actions/workflows/tests.yml/badge.svg?branch=main" alt="Status do workflow Testes e qualidade" />
  </a>
  <a href="https://docs.pytest.org/">
    <img src="https://img.shields.io/badge/pytest-32%20casos-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="32 casos de teste com pytest" />
  </a>
  <a href="https://docs.astral.sh/ruff/">
    <img src="https://img.shields.io/badge/Ruff-lint%20%2B%20format-D7FF64?style=for-the-badge&logo=ruff&logoColor=1A1A1A" alt="Ruff para lint e formatação" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/Licen%C3%A7a-MIT-2EA44F?style=for-the-badge" alt="Licença MIT" />
  </a>
</p>

<p>
  <a href="#visão-geral">Visão geral</a> •
  <a href="#funcionalidades">Funcionalidades</a> •
  <a href="#arquitetura">Arquitetura</a> •
  <a href="#como-executar">Execução</a> •
  <a href="#testes-e-qualidade">Testes</a> •
  <a href="#uso-do-github-copilot">Copilot</a>
</p>

</div>

---

## Visão geral

Este repositório reúne **11 funcionalidades em Python**, organizadas em três níveis de dificuldade. A lógica de cada exercício foi separada da interface de linha de comando, permitindo reutilização, testes independentes e evolução gradual do projeto.

O trabalho foi desenvolvido para o desafio da DIO **“Resolvendo Códigos em Python com o GitHub Copilot”**. A proposta foi ampliada com uma CLI interativa, validação de entradas, documentação técnica, 32 casos de teste, Ruff e GitHub Actions em Python 3.11, 3.12 e 3.13.

> [!IMPORTANT]
> A inteligência artificial foi utilizada como assistente de análise e sugestão. Toda alteração incorporada ao projeto permaneceu sob revisão e responsabilidade humana.

### Em palavras simples

Este projeto funciona como uma pequena caixa de ferramentas: o usuário escolhe uma opção no terminal, fornece uma informação e recebe um resultado. Além disso, testes automáticos conferem se os programas continuam funcionando, e o GitHub repete essa verificação sempre que o repositório é atualizado.

### Projeto em números

| Indicador | Resultado confirmado |
|---|---:|
| Funcionalidades principais | 11 |
| Níveis de dificuldade | 3 |
| Casos de teste | 32 |
| Versões verificadas no CI | Python 3.11, 3.12 e 3.13 |
| Interface | CLI interativa |
| Licença | MIT |

---

## Desafio DIO

O repositório é uma implementação própria criada a partir da proposta educacional disponibilizada no desafio da DIO.

| Critério | Como foi atendido |
|---|---|
| Aplicação prática | Algoritmos executáveis por uma interface interativa no terminal |
| Aperfeiçoamento da proposta | Organização por níveis, CLI, validações, testes, Ruff e CI |
| Código-fonte público | Módulos publicados em [`src/`](src/) |
| Documentação das decisões | Registro em [`docs/decisoes-tecnicas.md`](docs/decisoes-tecnicas.md) |
| Uso do GitHub | Histórico de commits, Pull Request e GitHub Actions |
| Evidências do processo | Registros em [`docs/evidencias.md`](docs/evidencias.md) |
| Material complementar | Testes, guia de contribuição, licença e documentos técnicos |

---

## Funcionalidades

### Nível básico

| Algoritmo | Objetivo | Comportamento relevante |
|---|---|---|
| Par ou ímpar | Identificar a paridade de um número inteiro | Rejeita tipos inadequados |
| Calculadora de média | Calcular a média de uma sequência de notas | Valida lista vazia e valores fora do contrato |
| Tabuada | Gerar uma tabuada completa | Aceita números positivos, zero e negativos |

### Nível intermediário

| Algoritmo | Objetivo | Comportamento relevante |
|---|---|---|
| Palíndromo | Verificar se um texto pode ser lido da mesma forma nos dois sentidos | Normaliza caixa, espaços e acentos |
| Frequência de palavras | Contar ocorrências em um texto | Normaliza palavras antes da contagem |
| Segundo maior | Encontrar o segundo maior valor distinto | Trata repetições, negativos e entradas insuficientes |
| Validador de senha | Avaliar uma senha segundo regras pedagógicas | Verifica tamanho, maiúscula, minúscula, número, símbolo e ausência de espaços |

### Nível avançado

| Algoritmo | Objetivo | Complexidade ou destaque |
|---|---|---|
| Busca binária | Localizar um valor em uma sequência ordenada | `O(log n)` e validação da ordenação |
| Bubble sort | Demonstrar uma ordenação didática | `O(n²)` |
| Ordenação eficiente | Ordenar usando `sorted` | Timsort, `O(n log n)` no pior caso |
| Fibonacci | Gerar uma sequência de termos | Implementação iterativa |
| Analisador de texto | Produzir estatísticas textuais | Contagens e palavra mais frequente |

> [!NOTE]
> O validador de senha é um exercício pedagógico. Ele não substitui políticas reais de autenticação, análise de vazamentos ou mecanismos de proteção de credenciais.

---

## Arquitetura

A CLI coordena a entrada e a saída. As regras permanecem em funções independentes, que podem ser testadas sem interação manual.

```mermaid
flowchart LR
    U[Usuário] --> CLI[CLI interativa]
    CLI --> B[Algoritmos básicos]
    CLI --> I[Algoritmos intermediários]
    CLI --> A[Algoritmos avançados]

    T[pytest] --> B
    T --> I
    T --> A
    T --> CLI

    CI[GitHub Actions] --> T
    CI --> R[Ruff]
    CI --> P[Python 3.11 · 3.12 · 3.13]
```

### Estrutura do repositório

```text
desafio-python-github-copilot/
├── .github/
│   └── workflows/
│       └── tests.yml
├── docs/
│   ├── decisoes-tecnicas.md
│   ├── evidencias.md
│   └── processo-com-copilot.md
├── src/
│   ├── avancado/
│   │   ├── analisador_texto.py
│   │   ├── busca_binaria.py
│   │   ├── fibonacci.py
│   │   └── ordenacao.py
│   ├── basico/
│   │   ├── calculadora_media.py
│   │   ├── tabuada.py
│   │   └── verificador_par.py
│   ├── intermediario/
│   │   ├── contador_frequencia.py
│   │   ├── palindromo.py
│   │   ├── segundo_maior.py
│   │   └── validador_senha.py
│   └── cli.py
├── tests/
│   ├── test_avancado.py
│   ├── test_basico.py
│   ├── test_cli.py
│   └── test_intermediario.py
├── CONTRIBUTING.md
├── ENTREGA-DIO.md
├── LICENSE
├── pyproject.toml
├── requirements-dev.txt
├── README.md
└── README.pt-BR.md
```

---

## Tecnologias e ferramentas

| Tecnologia | Versão ou configuração | Papel no projeto |
|---|---|---|
| Python | 3.11 ou superior | Implementação dos algoritmos e da CLI |
| pytest | `>=8.3,<10` | Testes automatizados e parametrização |
| pytest-cov | `>=6,<8` | Relatórios locais de cobertura, sem percentual publicado |
| Ruff | `>=0.12,<1` | Lint, organização de imports e formatação |
| Git | Histórico versionado | Controle das alterações |
| GitHub | Repositório e Pull Requests | Publicação, revisão e rastreabilidade |
| GitHub Actions | Matriz 3.11–3.13 | Integração contínua |
| GitHub Copilot | Assistente | Auditoria e sugestões submetidas à revisão humana |

---

## Como executar

### 1. Clonar o repositório

```bash
git clone https://github.com/matheusflorindo32/desafio-python-github-copilot.git
cd desafio-python-github-copilot
```

### 2. Criar o ambiente virtual

```bash
python -m venv .venv
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux ou macOS**

```bash
source .venv/bin/activate
```

### 3. Instalar as dependências

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
```

### 4. Iniciar a aplicação

```bash
python -m src.cli
```

---

## Exemplo de uso

```text
=== Laboratório de Algoritmos com Python e GitHub Copilot ===
1. Verificar par ou ímpar
2. Calcular média
3. Gerar tabuada
4. Verificar palíndromo
5. Contar frequência de palavras
6. Encontrar segundo maior número
7. Validar senha
8. Realizar busca binária
9. Ordenar valores
10. Gerar Fibonacci
11. Analisar texto
0. Sair

Escolha uma opção: 2
Notas separadas por vírgula: 8, 7.5, 9
Média: 8.17
```

Entradas inválidas são tratadas sem encerrar o menu:

```text
Escolha uma opção: 2
Notas separadas por vírgula:
Entrada inválida: informe ao menos uma nota
```

---

## Testes e qualidade

### Comandos principais

```bash
python -m pytest
ruff check .
ruff format --check .
python -m compileall src
```

### Cobertura local opcional

```bash
python -m pytest --cov=src --cov-report=term-missing
```

O repositório registra **32 casos de teste aprovados**, incluindo:

- resultados esperados para os algoritmos;
- entradas vazias;
- valores negativos e repetidos;
- tipos inadequados;
- validação de senha;
- busca e ordenação;
- recuperação da CLI diante de opções ou entradas inválidas;
- testes parametrizados para reduzir repetição.

Não é publicada uma porcentagem de cobertura no README, evitando transformar uma execução local não registrada em métrica oficial do projeto.

---

## Integração contínua

O workflow [`Testes e qualidade`](.github/workflows/tests.yml) é executado em eventos de `push` e `pull_request`.

Para cada versão da matriz — Python 3.11, 3.12 e 3.13 — o GitHub Actions:

1. baixa o repositório;
2. configura a versão correspondente do Python;
3. instala as dependências;
4. executa `ruff check .`;
5. executa `ruff format --check .`;
6. executa `python -m pytest`.

A estratégia usa `fail-fast: false`, permitindo que todas as versões sejam avaliadas mesmo quando uma delas falha.

[Consultar o histórico do workflow](https://github.com/matheusflorindo32/desafio-python-github-copilot/actions/workflows/tests.yml)

---

## Uso do GitHub Copilot

O Copilot foi empregado como **assistente de auditoria**, e não como fonte infalível ou responsável final pelo código.

### Processo adotado

```mermaid
flowchart LR
    A[Auditoria do projeto] --> B[Sugestões do Copilot]
    B --> C[Revisão humana]
    C --> D{A sugestão é correta e útil?}
    D -->|Sim| E[Implementação controlada]
    D -->|Não| F[Rejeição ou adiamento]
    E --> G[Testes e CI]
    G --> H[Registro das evidências]
```

| Sugestão analisada | Decisão | Justificativa |
|---|---|---|
| Matriz Python 3.11–3.13 | Aceita | Baixo risco e benefício verificável |
| CLI não interativa com `argparse` | Adiada | Ampliaria o escopo do desafio |
| `target-version` do Ruff como lista | Rejeitada | A configuração espera uma versão mínima única |

A matriz de compatibilidade foi implementada no [Pull Request nº 1](https://github.com/matheusflorindo32/desafio-python-github-copilot/pull/1) e validada pelo GitHub Actions.

Documentos relacionados:

- [`docs/processo-com-copilot.md`](docs/processo-com-copilot.md)
- [`docs/evidencias.md`](docs/evidencias.md)
- [`docs/decisoes-tecnicas.md`](docs/decisoes-tecnicas.md)

> [!TIP]
> O aprendizado central não foi “aceitar respostas da IA”, mas formular problemas, revisar sugestões, testar comportamentos e documentar decisões.

---

## Decisões técnicas

- **Separação de responsabilidades:** a CLI trata interação; os módulos concentram a lógica.
- **Funções pequenas:** facilitam leitura, reutilização e testes.
- **Type hints e docstrings:** tornam os contratos mais visíveis.
- **Exceções coerentes:** `TypeError` indica tipo inadequado e `ValueError`, valor fora do contrato.
- **Legibilidade:** nomes em português e soluções explícitas têm prioridade sobre atalhos difíceis de ensinar.
- **Complexidade:** busca binária demonstra `O(log n)`; bubble sort permanece como recurso didático; `sorted` representa a alternativa eficiente.
- **Qualidade automatizada:** pytest e Ruff reduzem regressões e inconsistências.

A justificativa completa está em [`docs/decisoes-tecnicas.md`](docs/decisoes-tecnicas.md).

---

## Documentação complementar

| Documento | Conteúdo |
|---|---|
| [`ENTREGA-DIO.md`](ENTREGA-DIO.md) | Checklist e informações da entrega |
| [`docs/decisoes-tecnicas.md`](docs/decisoes-tecnicas.md) | Arquitetura, padrões e limitações |
| [`docs/processo-com-copilot.md`](docs/processo-com-copilot.md) | Fluxo responsável de desenvolvimento assistido |
| [`docs/evidencias.md`](docs/evidencias.md) | Registros verificáveis do processo |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Regras para contribuições |

---

## Limitações atuais

| Limitação | Contexto |
|---|---|
| CLI exclusivamente interativa | O modo não interativo foi adiado para manter o escopo |
| Tokenização simplificada | Não pretende cobrir todas as regras linguísticas |
| Validação pedagógica de senha | Não mede, isoladamente, segurança real |
| Sem testes baseados em propriedades | `hypothesis` não foi incluído nesta etapa |
| Documentação em Markdown | Um portal com MkDocs ou Sphinx não foi priorizado |
| Mensagens do código em português | A documentação principal agora é bilíngue; a CLI preserva o idioma original do desafio |

---

## Roadmap

- adicionar execução não interativa com `argparse`;
- avaliar testes baseados em propriedades;
- ampliar os exemplos de uso;
- avaliar a tradução gradual de identificadores e mensagens em um projeto futuro;
- publicar documentação navegável;
- adicionar novos temas, como grafos, árvores e programação dinâmica;
- criar benchmarks antes de afirmar ganhos de desempenho;
- avaliar containerização.

Itens do roadmap são possibilidades futuras e não representam funcionalidades disponíveis atualmente.

---

## Contribuição

Contribuições são bem-vindas. O fluxo recomendado inclui:

1. criar um fork e uma branch baseada em `main`;
2. implementar a alteração com type hints, docstring e testes;
3. executar pytest e Ruff;
4. usar um commit curto e descritivo;
5. abrir um Pull Request explicando a mudança e a validação realizada.

Consulte [`CONTRIBUTING.md`](CONTRIBUTING.md) para os detalhes.

---

## Autor

**Matheus Florindo de Deus**

[![GitHub](https://img.shields.io/badge/GitHub-matheusflorindo32-181717?style=for-the-badge&logo=github)](https://github.com/matheusflorindo32)

---

## Licença

Distribuído sob a licença MIT. Consulte o arquivo [`LICENSE`](LICENSE).

---

<div align="center">

Desenvolvimento assistido por IA, validado por testes e revisão humana.

[Voltar ao início](#laboratório-de-algoritmos-com-python-e-github-copilot)

</div>