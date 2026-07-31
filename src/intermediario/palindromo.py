"""Verificação de palíndromo — tempo e espaço O(n)."""

import unicodedata


def normalizar_texto(texto: str) -> str:
    """Remove acentos e caracteres não alfanuméricos, e converte para minúsculas."""
    if not isinstance(texto, str):
        raise TypeError("texto deve ser uma string")
    sem_acentos = "".join(
        c for c in unicodedata.normalize("NFD", texto) if unicodedata.category(c) != "Mn"
    )
    return "".join(c.lower() for c in sem_acentos if c.isalnum())


def eh_palindromo(texto: str) -> bool:
    """Verifica palíndromo ignorando acentos, espaços e caixa.

    Exemplo: ``eh_palindromo('Socorram-me, subi no ônibus em Marrocos')``.
    Texto vazio normalizado não é considerado palíndromo.
    """
    normalizado = normalizar_texto(texto)
    return bool(normalizado) and normalizado == normalizado[::-1]
