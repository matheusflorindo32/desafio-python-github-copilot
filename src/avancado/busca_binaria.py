"""Busca binária — tempo O(log n), espaço O(1)."""

from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def busca_binaria(valores: Sequence[T], alvo: T) -> int:
    """Retorna o índice do alvo em sequência crescente, ou -1.

    Exemplo: ``busca_binaria([1, 3, 5], 3) == 1``.
    """
    if isinstance(valores, (str, bytes)):
        raise TypeError("valores deve ser uma sequência")
    if any(valores[i] > valores[i + 1] for i in range(len(valores) - 1)):
        raise ValueError("a sequência deve estar em ordem crescente")
    inicio, fim = 0, len(valores) - 1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if valores[meio] == alvo:
            return meio
        if valores[meio] < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1
