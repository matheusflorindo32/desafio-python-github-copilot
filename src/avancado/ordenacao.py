"""Ordenações didática e eficiente."""

from collections.abc import Iterable
from typing import TypeVar

T = TypeVar("T")


def bubble_sort(valores: Iterable[T]) -> list[T]:
    """Ordena sem alterar a entrada; tempo O(n²), espaço O(n)."""
    if isinstance(valores, (str, bytes)):
        raise TypeError("valores deve ser uma coleção")
    resultado = list(valores)
    for fim in range(len(resultado) - 1, 0, -1):
        trocou = False
        for i in range(fim):
            if resultado[i] > resultado[i + 1]:
                resultado[i], resultado[i + 1] = resultado[i + 1], resultado[i]
                trocou = True
        if not trocou:
            break
    return resultado


def ordenacao_eficiente(valores: Iterable[T]) -> list[T]:
    """Usa ``sorted`` (Timsort): O(n log n) no pior caso e espaço O(n)."""
    if isinstance(valores, (str, bytes)):
        raise TypeError("valores deve ser uma coleção")
    return sorted(valores)
