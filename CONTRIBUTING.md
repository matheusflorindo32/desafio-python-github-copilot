# Como contribuir

1. Faça um fork e crie uma branch a partir de `main`.
2. Crie o ambiente: `python -m venv .venv` e ative-o.
3. Instale: `python -m pip install -r requirements-dev.txt`.
4. Execute `python -m pytest`, `ruff check .` e `ruff format --check .`.
5. Use commits curtos no padrão Conventional Commits, como `feat: add new exercise`.
6. Abra um pull request explicando a mudança e os testes realizados.

Não envie credenciais, ambientes virtuais ou arquivos `.env`. Novos algoritmos devem incluir
type hints, docstring, validação de entrada, complexidade e testes.
