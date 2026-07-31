import pytest

from src.avancado.analisador_texto import analisar_texto
from src.avancado.busca_binaria import busca_binaria
from src.avancado.fibonacci import fibonacci
from src.avancado.ordenacao import bubble_sort, ordenacao_eficiente


def test_busca_binaria() -> None:
    assert busca_binaria([-2, 0, 3, 8], 3) == 2
    assert busca_binaria([], 3) == -1
    assert busca_binaria([1, 2], 9) == -1


def test_busca_exige_ordem() -> None:
    with pytest.raises(ValueError):
        busca_binaria([2, 1], 1)


@pytest.mark.parametrize("ordenador", [bubble_sort, ordenacao_eficiente])
def test_ordenacao(ordenador) -> None:
    original = [3, -1, 3, 0]
    assert ordenador(original) == [-1, 0, 3, 3]
    assert original == [3, -1, 3, 0]
    assert ordenador([]) == []


def test_fibonacci() -> None:
    assert fibonacci(0) == []
    assert fibonacci(7) == [0, 1, 1, 2, 3, 5, 8]


def test_fibonacci_invalido() -> None:
    with pytest.raises(ValueError):
        fibonacci(-1)


def test_analisador_texto() -> None:
    assert analisar_texto("Olá, olá mundo!") == {
        "caracteres": 15,
        "palavras": 3,
        "palavras_unicas": 2,
        "palavra_mais_frequente": "ola",
        "frequencias": {"ola": 2, "mundo": 1},
    }


def test_analisador_vazio() -> None:
    assert analisar_texto("")["palavra_mais_frequente"] is None
