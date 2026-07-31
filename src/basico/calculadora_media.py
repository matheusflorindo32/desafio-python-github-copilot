"""Cálculo de média — tempo O(n), espaço O(1)."""

from collections.abc import Iterable


def calcular_media(notas: Iterable[float]) -> float:
    """Calcula a média aritmética de notas entre 0 e 10.

    Exemplo: ``calcular_media([7, 9]) == 8``.
    """
    if isinstance(notas, (str, bytes)):
        raise TypeError("notas deve ser uma coleção numérica")
    valores = list(notas)
    if not valores:
        raise ValueError("informe ao menos uma nota")
    if any(isinstance(n, bool) or not isinstance(n, (int, float)) for n in valores):
        raise TypeError("todas as notas devem ser numéricas")
    if any(not 0 <= n <= 10 for n in valores):
        raise ValueError("as notas devem estar entre 0 e 10")
    return sum(valores) / len(valores)
