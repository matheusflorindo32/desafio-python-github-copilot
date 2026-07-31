import pytest

from src.intermediario.contador_frequencia import contar_palavras
from src.intermediario.palindromo import eh_palindromo
from src.intermediario.segundo_maior import segundo_maior
from src.intermediario.validador_senha import validar_senha


def test_palindromo_com_acentos_e_caixa() -> None:
    assert eh_palindromo("Ávida dá diva!")


@pytest.mark.parametrize("texto", ["", "   "])
def test_palindromo_vazio(texto: str) -> None:
    assert not eh_palindromo(texto)


def test_frequencia_normaliza_acentos_e_caixa() -> None:
    assert contar_palavras("Olá olá, OLA mundo") == {"ola": 3, "mundo": 1}


def test_frequencia_vazia() -> None:
    assert contar_palavras("") == {}


def test_segundo_maior_distinto_com_repetidos_e_negativos() -> None:
    assert segundo_maior([-5, -1, -1, -3]) == -3


@pytest.mark.parametrize("valores", [[], [2], [2, 2]])
def test_segundo_maior_insuficiente(valores: list[int]) -> None:
    with pytest.raises(ValueError):
        segundo_maior(valores)


def test_senha_valida() -> None:
    assert validar_senha("Segura#1")[0]


def test_senha_lista_todos_os_problemas() -> None:
    valida, problemas = validar_senha("abc")
    assert not valida
    assert len(problemas) == 4
