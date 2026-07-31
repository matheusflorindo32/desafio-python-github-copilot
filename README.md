<div align="center">

**English** | [Português do Brasil](README.pt-BR.md)

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1020,45:172554,100:2563EB&height=220&section=header&text=Python%20Algorithms%20Lab&fontSize=44&fontColor=FFFFFF&animation=fadeIn&fontAlignY=38&desc=Testing%20%E2%80%A2%20Code%20Quality%20%E2%80%A2%20Continuous%20Integration%20%E2%80%A2%20GitHub%20Copilot&descSize=16&descAlignY=58" alt="Python Algorithms Lab with testing, continuous integration, and GitHub Copilot" />

<h1>Python Algorithms Lab with GitHub Copilot</h1>

<p>
  A tested Python CLI project featuring <strong>11 algorithmic exercises</strong>,
  <strong>32 pytest cases</strong>, automated code-quality checks, and continuous
  integration across <strong>Python 3.11, 3.12, and 3.13</strong>.
</p>

<p>
  <a href="https://www.python.org/">
    <img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.11 or newer" />
  </a>
  <a href="https://github.com/matheusflorindo32/desafio-python-github-copilot/actions/workflows/tests.yml">
    <img src="https://github.com/matheusflorindo32/desafio-python-github-copilot/actions/workflows/tests.yml/badge.svg?branch=main" alt="Tests and quality workflow status" />
  </a>
  <a href="https://docs.pytest.org/">
    <img src="https://img.shields.io/badge/pytest-32%20cases-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="32 pytest cases" />
  </a>
  <a href="https://docs.astral.sh/ruff/">
    <img src="https://img.shields.io/badge/Ruff-lint%20%2B%20format-D7FF64?style=for-the-badge&logo=ruff&logoColor=1A1A1A" alt="Ruff for linting and formatting" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-2EA44F?style=for-the-badge" alt="MIT License" />
  </a>
</p>

<p>
  <a href="#overview">Overview</a> •
  <a href="#what-this-project-demonstrates">Engineering skills</a> •
  <a href="#features">Features</a> •
  <a href="#architecture">Architecture</a> •
  <a href="#getting-started">Getting started</a> •
  <a href="#tests-and-code-quality">Tests</a> •
  <a href="#responsible-use-of-github-copilot">Copilot</a>
</p>

</div>

---

## Overview

This repository is a modular Python learning project built around **11 small, independently testable features**. The business logic is separated from the command-line interface, making the code easier to understand, test, reuse, and extend.

The project combines algorithm practice with engineering practices commonly expected in professional repositories: input validation, explicit exceptions, type hints, docstrings, automated tests, linting, formatting checks, Git-based review, and multi-version continuous integration.

> [!IMPORTANT]
> Artificial intelligence was used as an analysis and suggestion assistant. Every accepted change remained subject to human review, technical verification, and testing.

### Recruiter snapshot

| Signal | Evidence in this repository |
|---|---|
| Python fundamentals | 11 exercises across basic, intermediate, and advanced levels |
| Testing discipline | 32 pytest cases, including edge cases and invalid inputs |
| Code quality | Ruff linting, import organization, and formatting checks |
| Compatibility | CI runs on Python 3.11, 3.12, and 3.13 |
| Software design | CLI separated from reusable algorithm modules |
| Error handling | Explicit `TypeError` and `ValueError` contracts |
| Technical communication | Architecture, decisions, evidence, and contribution guides |
| AI literacy | Copilot suggestions reviewed, accepted, rejected, or deferred with reasons |

### In plain English

The application works like a small toolbox. A user selects an option in the terminal, provides input, and receives a result. Automated tests check that the tools behave correctly, while GitHub Actions repeats the validation whenever the repository changes.

### Project at a glance

| Metric | Confirmed value |
|---|---:|
| Main features | 11 |
| Difficulty levels | 3 |
| Test cases | 32 |
| Python versions in CI | 3.11, 3.12, and 3.13 |
| Interface | Interactive CLI |
| License | MIT |

---

## What this project demonstrates

- Breaking problems into small, testable functions
- Separating domain logic from user interaction
- Designing explicit function contracts with type hints and docstrings
- Validating inputs and handling failure paths deliberately
- Writing unit and parametrized tests with pytest
- Covering empty values, duplicates, negative numbers, invalid types, and boundary cases
- Enforcing code quality automatically with Ruff
- Using GitHub Actions for multi-version continuous integration
- Working through branches and Pull Requests
- Reviewing AI-generated suggestions critically instead of accepting them automatically
- Documenting architectural decisions, limitations, and future work

---

## Features

### Basic level

| Algorithm | Purpose | Relevant behavior |
|---|---|---|
| Even or odd | Determine the parity of an integer | Rejects inappropriate types |
| Average calculator | Calculate the arithmetic mean of grades | Validates empty input and values outside the accepted range |
| Multiplication table | Generate a complete multiplication table | Supports positive numbers, zero, and negative numbers |

### Intermediate level

| Algorithm | Purpose | Relevant behavior |
|---|---|---|
| Palindrome checker | Determine whether text reads the same in both directions | Normalizes case, spacing, and accents |
| Word-frequency counter | Count occurrences in a text | Normalizes words before counting |
| Second-largest value | Find the second-largest distinct number | Handles duplicates, negatives, and insufficient input |
| Password validator | Evaluate a password against educational rules | Checks length, uppercase, lowercase, number, symbol, and absence of spaces |

### Advanced level

| Algorithm | Purpose | Complexity or highlight |
|---|---|---|
| Binary search | Find a value in a sorted sequence | `O(log n)` with ordering validation |
| Bubble sort | Demonstrate a didactic sorting algorithm | `O(n²)` |
| Efficient sorting | Sort values with Python's `sorted` | Timsort, `O(n log n)` worst case |
| Fibonacci sequence | Generate a requested number of terms | Iterative implementation |
| Text analyzer | Produce text statistics | Counts and most-frequent-word analysis |

> [!NOTE]
> The password validator is an educational exercise. It does not replace production authentication policies, leaked-password checks, credential protection, or risk-based security controls.

---

## Architecture

The CLI coordinates input and output. The algorithm modules remain independent and can be tested without manual terminal interaction.

```mermaid
flowchart LR
    U[User] --> CLI[Interactive CLI]
    CLI --> B[Basic algorithms]
    CLI --> I[Intermediate algorithms]
    CLI --> A[Advanced algorithms]

    T[pytest] --> B
    T --> I
    T --> A
    T --> CLI

    CI[GitHub Actions] --> T
    CI --> R[Ruff]
    CI --> P[Python 3.11 · 3.12 · 3.13]
```

### Repository structure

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

> [!NOTE]
> Source identifiers and CLI messages remain in Portuguese because the project originated from a Brazilian educational challenge. The primary project documentation is now available in English, with a complete Portuguese version preserved in [`README.pt-BR.md`](README.pt-BR.md).

---

## Technology stack

| Technology | Version or configuration | Role |
|---|---|---|
| Python | 3.11 or newer | Algorithms and CLI implementation |
| pytest | `>=8.3,<10` | Automated and parametrized tests |
| pytest-cov | `>=6,<8` | Optional local coverage reports; no percentage is claimed publicly |
| Ruff | `>=0.12,<1` | Linting, import organization, and formatting |
| Git | Versioned history | Change tracking |
| GitHub | Repository and Pull Requests | Publishing, review, and traceability |
| GitHub Actions | Python 3.11–3.13 matrix | Continuous integration |
| GitHub Copilot | Assistant | Repository audit and suggestions under human review |

---

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/matheusflorindo32/desafio-python-github-copilot.git
cd desafio-python-github-copilot
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux or macOS**

```bash
source .venv/bin/activate
```

### 3. Install development dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
```

### 4. Run the application

```bash
python -m src.cli
```

---

## CLI demo

The interface remains in Portuguese, matching the original educational context:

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

Invalid input is handled without terminating the menu:

```text
Escolha uma opção: 2
Notas separadas por vírgula:
Entrada inválida: informe ao menos uma nota
```

---

## Tests and code quality

### Main validation commands

```bash
python -m pytest
ruff check .
ruff format --check .
python -m compileall src
```

### Optional local coverage report

```bash
python -m pytest --cov=src --cov-report=term-missing
```

The repository records **32 passing test cases**, covering areas such as:

- expected results for the implemented algorithms;
- empty inputs;
- negative and duplicate values;
- invalid types;
- password-rule failures;
- search and sorting behavior;
- CLI recovery after invalid options or data;
- parametrized scenarios that reduce duplicated test code.

No coverage percentage is published in this README, avoiding an unsupported quality claim based on an unrecorded local run.

---

## Continuous integration

The [`Tests and quality`](.github/workflows/tests.yml) workflow runs on both `push` and `pull_request` events.

For each matrix version — Python 3.11, 3.12, and 3.13 — GitHub Actions:

1. checks out the repository;
2. configures the selected Python version;
3. installs the dependencies;
4. runs `ruff check .`;
5. runs `ruff format --check .`;
6. runs `python -m pytest`.

The matrix uses `fail-fast: false`, allowing every supported version to complete even when another matrix entry fails.

[View the workflow history](https://github.com/matheusflorindo32/desafio-python-github-copilot/actions/workflows/tests.yml)

---

## Responsible use of GitHub Copilot

GitHub Copilot was used as an **audit and suggestion assistant**, not as an infallible source or the final owner of technical decisions.

### Review process

```mermaid
flowchart LR
    A[Repository audit] --> B[Copilot suggestions]
    B --> C[Human review]
    C --> D{Correct and useful?}
    D -->|Yes| E[Controlled implementation]
    D -->|No| F[Reject or defer]
    E --> G[Tests and CI]
    G --> H[Evidence and documentation]
```

| Suggestion reviewed | Decision | Rationale |
|---|---|---|
| Python 3.11–3.13 CI matrix | Accepted | Low risk and measurable compatibility benefit |
| Non-interactive CLI with `argparse` | Deferred | Would expand the challenge scope |
| Ruff `target-version` as a list | Rejected | Ruff expects one minimum target version |

The compatibility matrix was implemented through [Pull Request #1](https://github.com/matheusflorindo32/desafio-python-github-copilot/pull/1) and validated by GitHub Actions.

Related records:

- [`docs/processo-com-copilot.md`](docs/processo-com-copilot.md)
- [`docs/evidencias.md`](docs/evidencias.md)
- [`docs/decisoes-tecnicas.md`](docs/decisoes-tecnicas.md)

> [!TIP]
> The central lesson was not to accept AI output, but to define contracts, review suggestions, test behavior, and document decisions.

---

## Engineering decisions

- **Separation of concerns:** the CLI handles interaction while modules contain the logic.
- **Small functions:** improve readability, reuse, and testability.
- **Type hints and docstrings:** make contracts visible to readers and development tools.
- **Explicit exceptions:** `TypeError` represents an invalid type; `ValueError` represents a value outside the accepted contract.
- **Readable solutions:** clear educational implementations are preferred over compact but obscure shortcuts.
- **Complexity awareness:** binary search demonstrates `O(log n)`; bubble sort remains intentionally didactic; `sorted` represents the efficient alternative.
- **Automated safeguards:** pytest and Ruff reduce regressions and inconsistencies.

The full rationale is documented in [`docs/decisoes-tecnicas.md`](docs/decisoes-tecnicas.md).

---

## Project context: DIO challenge

This repository was developed for DIO's **“Resolvendo Códigos em Python com o GitHub Copilot”** educational challenge.

The original learning scope was expanded with:

- a modular three-level structure;
- an interactive CLI;
- explicit input validation;
- 32 test cases;
- Ruff quality checks;
- multi-version continuous integration;
- technical decision records;
- documented human review of AI-generated suggestions.

The Portuguese delivery context and checklist remain available in [`ENTREGA-DIO.md`](ENTREGA-DIO.md) and [`README.pt-BR.md`](README.pt-BR.md).

---

## Supporting documentation

| Document | Purpose |
|---|---|
| [`README.pt-BR.md`](README.pt-BR.md) | Complete Brazilian Portuguese version |
| [`ENTREGA-DIO.md`](ENTREGA-DIO.md) | Challenge delivery checklist and context |
| [`docs/decisoes-tecnicas.md`](docs/decisoes-tecnicas.md) | Architecture, patterns, complexity, and limitations |
| [`docs/processo-com-copilot.md`](docs/processo-com-copilot.md) | Responsible AI-assisted development process |
| [`docs/evidencias.md`](docs/evidencias.md) | Verifiable process records |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Contribution requirements |

---

## Current limitations

| Limitation | Context |
|---|---|
| Interactive-only CLI | A non-interactive mode was deferred to preserve scope |
| Portuguese source identifiers and messages | Preserved from the original Brazilian challenge |
| Simplified tokenization | Does not aim to cover complete linguistic rules |
| Educational password validation | Does not measure real-world password security by itself |
| No property-based tests | `hypothesis` was not included in this iteration |
| Markdown-only documentation | A MkDocs or Sphinx portal was not prioritized |

---

## Roadmap

- add a non-interactive `argparse` execution mode;
- evaluate property-based testing;
- expand usage examples;
- consider English identifiers and messages in a future international-first project;
- publish navigable documentation;
- add topics such as graphs, trees, and dynamic programming;
- create benchmarks before making performance claims;
- evaluate containerization.

Roadmap items are future possibilities and are not presented as currently available features.

---

## Contributing

Contributions are welcome. The recommended workflow is:

1. fork the repository and create a branch from `main`;
2. implement the change with type hints, a docstring, and tests;
3. run pytest and Ruff;
4. use a short, descriptive commit message;
5. open a Pull Request explaining the change and its validation.

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the complete guidance.

---

## Author

**Matheus Florindo de Deus**

[![GitHub](https://img.shields.io/badge/GitHub-matheusflorindo32-181717?style=for-the-badge&logo=github)](https://github.com/matheusflorindo32)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Matheus%20Florindo-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/matheus-florindo-de-deus-b953b017a/)

---

## License

Distributed under the MIT License. See [`LICENSE`](LICENSE).

---

<div align="center">

AI-assisted development, validated through tests and human review.

[Back to top](#python-algorithms-lab-with-github-copilot)

</div>