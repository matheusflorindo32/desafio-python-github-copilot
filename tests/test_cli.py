from unittest.mock import patch

from src.cli import main


def test_cli_recupera_opcao_invalida_e_sai(capsys) -> None:
    with patch("builtins.input", side_effect=["x", "0"]):
        main()
    saida = capsys.readouterr().out
    assert "Opção inválida" in saida
    assert "Até a próxima" in saida


def test_cli_recupera_entrada_invalida(capsys) -> None:
    with patch("builtins.input", side_effect=["1", "abc", "0"]):
        main()
    assert "Entrada inválida" in capsys.readouterr().out
