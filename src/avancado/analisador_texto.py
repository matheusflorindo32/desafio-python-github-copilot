"""Análise textual — tempo e espaço O(n)."""

from typing import TypedDict

from src.intermediario.contador_frequencia import contar_palavras


class AnaliseTexto(TypedDict):
    caracteres: int
    palavras: int
    palavras_unicas: int
    palavra_mais_frequente: str | None
    frequencias: dict[str, int]


def analisar_texto(texto: str) -> AnaliseTexto:
    """Resume caracteres e frequência de palavras; empates preservam a primeira palavra."""
    if not isinstance(texto, str):
        raise TypeError("texto deve ser uma string")
    frequencias = contar_palavras(texto)
    mais_frequente = max(frequencias, key=frequencias.get) if frequencias else None
    return {
        "caracteres": len(texto),
        "palavras": sum(frequencias.values()),
        "palavras_unicas": len(frequencias),
        "palavra_mais_frequente": mais_frequente,
        "frequencias": frequencias,
    }
