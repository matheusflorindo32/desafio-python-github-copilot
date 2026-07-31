"""Verificação de paridade — tempo e espaço O(1)."""


def eh_par(numero: int) -> bool:
    """Retorna ``True`` quando ``numero`` é par.

    Exemplo: ``eh_par(4) is True``.
    """
    if isinstance(numero, bool) or not isinstance(numero, int):
        raise TypeError("numero deve ser um inteiro")
    return numero % 2 == 0
