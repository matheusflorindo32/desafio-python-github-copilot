"""Fibonacci iterativo — tempo O(n), espaço O(n) para o resultado."""


def fibonacci(quantidade: int) -> list[int]:
    """Retorna os primeiros termos, começando por 0.

    Exemplo: ``fibonacci(5) == [0, 1, 1, 2, 3]``.
    """
    if isinstance(quantidade, bool) or not isinstance(quantidade, int):
        raise TypeError("quantidade deve ser um inteiro")
    if quantidade < 0:
        raise ValueError("quantidade não pode ser negativa")
    sequencia: list[int] = []
    anterior, atual = 0, 1
    for _ in range(quantidade):
        sequencia.append(anterior)
        anterior, atual = atual, anterior + atual
    return sequencia
