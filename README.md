# Laboratório de Algoritmos com Python e GitHub Copilot

[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-green.svg)](LICENSE)

Projeto desenvolvido para o desafio **“Resolvendo Códigos em Python com o GitHub Copilot”** da
DIO. Ele reúne algoritmos do básico ao avançado e demonstra um fluxo responsável de
desenvolvimento assistido por inteligência artificial, com revisão humana, testes e documentação.

## Objetivos

- praticar decomposição de problemas e algoritmos;
- aplicar type hints, docstrings e tratamento de erros;
- comparar soluções didáticas e eficientes;
- automatizar testes e qualidade;
- registrar benefícios e limites do apoio de IA.

## Tecnologias

Python 3.11+, pytest, pytest-cov, Ruff, Git, GitHub e GitHub Actions. O projeto não possui
dependências externas em tempo de execução.

## Estrutura

```text
.
├── .github/workflows/tests.yml
├── docs/
│   ├── decisoes-tecnicas.md
│   ├── evidencias.md
│   └── processo-com-copilot.md
├── src/
│   ├── basico/
│   ├── intermediario/
│   ├── avancado/
│   └── cli.py
├── tests/
├── CONTRIBUTING.md
├── LICENSE
├── pyproject.toml
└── requirements-dev.txt
```

## Algoritmos implementados

| Nível | Algoritmos |
|---|---|
| Básico | par ou ímpar, média de notas e tabuada |
| Intermediário | palíndromo normalizado, frequência de palavras, segundo maior distinto e senha |
| Avançado | busca binária, bubble sort, `sorted`, Fibonacci iterativo e análise de texto |

Cada módulo define comportamento para entradas inválidas e casos extremos. Bubble sort é mantido
como recurso didático; para uso geral, a alternativa com `sorted` é mais eficiente.

## Instalação

```bash
git clone https://github.com/matheusflorindo32/desafio-python-github-copilot.git
cd desafio-python-github-copilot
python -m venv .venv
```

Ative o ambiente (`.venv\Scripts\activate` no Windows ou `source .venv/bin/activate` no Linux e
macOS) e instale as ferramentas:

```bash
python -m pip install -r requirements-dev.txt
```

## Execução

```bash
python -m src.cli
```

O menu oferece os 11 exercícios e permanece ativo após uma entrada inválida. Exemplo:

```text
Escolha uma opção: 4
Texto: Ávida dá diva!
É palíndromo.
```

As funções também podem ser importadas:

```python
from src.avancado.fibonacci import fibonacci

print(fibonacci(7))  # [0, 1, 1, 2, 3, 5, 8]
```

## Testes e qualidade

```bash
python -m pytest
python -m pytest --cov=src --cov-report=term-missing
ruff check .
ruff format --check .
python -m compileall src
```

O workflow **Testes e qualidade** repete lint, formatação e testes em todo `push` e
`pull_request`.

## Como o GitHub Copilot foi explorado

O projeto documenta como prompts específicos podem apoiar uma primeira implementação,
refatoração, descoberta de casos extremos, testes e documentação. O processo completo e exemplos
de prompts estão em [docs/processo-com-copilot.md](docs/processo-com-copilot.md).

Isso não significa aceitar sugestões automaticamente. Código gerado pode estar incorreto,
inseguro, excessivamente complexo ou incompatível com o contrato esperado.

## Decisões técnicas

Funções puras foram separadas da interface para facilitar reuso e testes. `pytest` torna os casos
legíveis, enquanto Ruff concentra lint e formatação. As decisões, complexidades e limitações estão
detalhadas em [docs/decisoes-tecnicas.md](docs/decisoes-tecnicas.md).

## Principais aprendizados

- decompor problemas em funções pequenas e contratos claros;
- elaborar prompts com entradas, saídas, restrições e casos extremos;
- revisar criticamente sugestões de IA;
- proteger comportamento com testes automatizados;
- registrar decisões em documentação técnica;
- organizar mudanças com Git e commits semânticos;
- preparar e publicar um projeto reproduzível no GitHub.

## Uso responsável de inteligência artificial

Toda sugestão deve ser **revisada, testada e compreendida** antes de ser incorporada. Dados
sensíveis não devem ser enviados a assistentes, licenças precisam ser respeitadas e a decisão final
continua sendo responsabilidade do desenvolvedor.

## Limitações

- A tokenização é intencionalmente simples e não realiza análise linguística completa.
- A validação de senha verifica composição, não vazamentos, entropia ou reutilização.
- A busca binária valida a ordenação em O(n) para produzir um erro didático claro.
- A CLI é interativa e não oferece argumentos de linha de comando não interativos.

## Melhorias futuras

- adicionar testes baseados em propriedades;
- oferecer modo não interativo com `argparse`;
- internacionalizar mensagens;
- publicar documentação navegável;
- ampliar exemplos comparativos de prompts e refatorações.

## Autor

**Matheus Florindo de Deus** — [github.com/matheusflorindo32](https://github.com/matheusflorindo32)

## Licença

Distribuído sob a [Licença MIT](LICENSE).
