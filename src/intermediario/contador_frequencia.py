"""Frequência de palavras — tempo e espaço O(n)."""

import re
import unicodedata
from collections import Counter


def contar_palavras(texto: str) -> dict[str, int]:
    """Conta palavras sem diferenciar caixa ou acentos.

    Exemplo: ``contar_palavras('Olá, ola!') == {'ola': 2}``.
    """
    if not isinstance(texto, str):
        raise TypeError("texto deve ser uma string")
    texto = "".join(
        c for c in unicodedata.normalize("NFD", texto.lower()) if unicodedata.category(c) != "Mn"
    )
    return dict(Counter(re.findall(r"[\w]+", texto, flags=re.UNICODE)))
