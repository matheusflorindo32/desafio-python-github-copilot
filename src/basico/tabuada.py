"""Geração de tabuada — tempo e espaço O(limite)."""


def gerar_tabuada(numero: int, limite: int = 10) -> list[str]:
    """Gera linhas da tabuada, inclusive para números negativos.

    Exemplo: ``gerar_tabuada(2, 2) == ['2 x 1 = 2', '2 x 2 = 4']``.
    """
    if any(isinstance(v, bool) or not isinstance(v, int) for v in (numero, limite)):
        raise TypeError("numero e limite devem ser inteiros")
    if limite < 1:
        raise ValueError("limite deve ser positivo")
    return [f"{numero} x {i} = {numero * i}" for i in range(1, limite + 1)]
