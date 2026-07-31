import pytest

from src.basico.calculadora_media import calcular_media
from src.basico.tabuada import gerar_tabuada
from src.basico.verificador_par import eh_par


@pytest.mark.parametrize(("numero", "esperado"), [(2, True), (-3, False), (0, True)])
def test_paridade(numero: int, esperado: bool) -> None:
    assert eh_par(numero) is esperado


def test_paridade_rejeita_bool() -> None:
    with pytest.raises(TypeError):
        eh_par(True)


def test_media() -> None:
    assert calcular_media([5, 7.5, 10]) == 7.5


@pytest.mark.parametrize("notas", [[], [-1, 8], [11], ["dez"]])
def test_media_invalida(notas: list[object]) -> None:
    with pytest.raises((TypeError, ValueError)):
        calcular_media(notas)  # type: ignore[arg-type]


def test_tabuada_negativa() -> None:
    assert gerar_tabuada(-2, 2) == ["-2 x 1 = -2", "-2 x 2 = -4"]


def test_tabuada_limite_invalido() -> None:
    with pytest.raises(ValueError):
        gerar_tabuada(2, 0)
