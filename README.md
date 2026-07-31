<div align="center">

# Laboratório de Algoritmos com Python e GitHub Copilot

Uma coleção estruturada de algoritmos em Python, com testes automatizados, integração contínua e desenvolvimento assistido por inteligência artificial.

[![Python](https://img.shields.io/badge/Python-3.11%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Testes e qualidade](https://github.com/matheusflorindo32/desafio-python-github-copilot/actions/workflows/tests.yml/badge.svg)](https://github.com/matheusflorindo32/desafio-python-github-copilot/actions/workflows/tests.yml)
[![Licença MIT](https://img.shields.io/badge/Licença-MIT-green.svg)](LICENSE)
[![pytest](https://img.shields.io/badge/pytest-32%20testes-yellow?logo=pytest)](https://docs.pytest.org/)
[![Ruff](https://img.shields.io/badge/Ruff-lint%20%26%20format-261230?logo=ruff)](https://docs.astral.sh/ruff/)

[Sobre o projeto](#-sobre-o-projeto) •
[Destaques](#-destaques) •
[Algoritmos](#-algoritmos) •
[Como executar](#-como-executar) •
[Testes](#-testes-e-qualidade) •
[Integração contínua](#-integração-contínua) •
[Copilot](#-como-o-github-copilot-foi-utilizado)

</div>

---

## 📋 Sobre o projeto

Este repositório reúne **11 algoritmos em Python**, organizados em três níveis de dificuldade — básico, intermediário e avançado. Cada algoritmo é uma função independente, com validação de entrada, documentação e testes automatizados.

O projeto foi construído como entrega do desafio da DIO **"Resolvendo Códigos em Python com o GitHub Copilot"**, mas expandiu a proposta original ao adicionar uma interface de linha de comando interativa, 32 testes com pytest, lint com Ruff e integração contínua via GitHub Actions.

A inteligência artificial foi utilizada como assistente de análise e sugestão, não como autora do código. Toda sugestão do GitHub Copilot passou por revisão humana antes de ser incorporada. O resultado é um código robusto, didático e pronto para ser usado como referência de portfólio.

> **Em uma frase:** se você quer ver como Python, testes, CI e revisão crítica de IA se combinam em um projeto educacional, este repositório é um exemplo funcional.

---

## ✨ Destaques

| Dimensão | Detalhe |
|----------|---------|
| **Algoritmos** | 11 funcionalidades, de verificador de paridade a busca binária |
| **Testes** | 32 testes automatizados com pytest, cobrindo entradas válidas e casos extremos |
| **Compatibilidade** | Validado automaticamente em Python 3.11, 3.12 e 3.13 |
| **Interação** | CLI interativa com menu numérico e recuperação de erros |
| **Qualidade** | Lint e formatação com Ruff; type hints e docstrings em todas as funções |
| **Transparência** | Documentação completa do uso do GitHub Copilot, com evidências |
| **Licença** | MIT — aberto para estudo e contribuição |

---

## 🎯 Critérios do desafio DIO atendidos

O projeto atende objetivamente aos critérios de entrega:

1. **Reprodução ou aperfeiçoamento** — partiu da proposta educacional e expandiu para CLI, testes e CI.
2. **Aplicação prática** — algoritmos executáveis via terminal, com validação de entrada real.
3. **Documentação das decisões** — registrada em [`docs/decisoes-tecnicas.md`](docs/decisoes-tecnicas.md).
4. **Uso do GitHub** — repositório público, issues habilitadas, histórico de commits organizado.
5. **Código-fonte publicado** — disponível em `src/` com estrutura modular.
6. **README detalhado** — este documento.
7. **Arquivos complementares** — `docs/`, `tests/`, `CONTRIBUTING.md`, `LICENSE` e `.github/workflows/`.

---

## 📚 Referência do desafio

Este projeto é uma implementação própria, criada a partir da proposta educacional da DIO:

> **Desafio:** Resolvendo Códigos em Python com o
