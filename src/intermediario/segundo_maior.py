"""Segundo maior valor distinto — tempo O(n), espaço O(1)."""

from collections.abc import Iterable


def segundo_maior(numeros: Iterable[float]) -> float:
    """Retorna o segundo maior número distinto.

    Exemplo: ``segundo_maior([3, 1, 3, 2]) == 2``.
    """
    if isinstance(numeros, (str, bytes)):
        raise TypeError("numeros deve ser uma coleção numérica")
    maior = segundo = None
    encontrou = False
    for numero in numeros:
        if isinstance(numero, bool) or not isinstance(numero, (int, float)):
            raise TypeError("todos os valores devem ser numéricos")
        encontrou = True
        if maior is None or numero > maior:
            if numero != maior:
                segundo, maior = maior, numero
        elif numero != maior and (segundo is None or numero > segundo):
            segundo = numero
    if not encontrou or segundo is None:
        raise ValueError("informe ao menos dois valores distintos")
    return segundo
