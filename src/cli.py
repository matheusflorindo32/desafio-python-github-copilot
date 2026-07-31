"""Interface interativa do laboratório de algoritmos."""

from collections.abc import Callable

from src.avancado.analisador_texto import analisar_texto
from src.avancado.busca_binaria import busca_binaria
from src.avancado.fibonacci import fibonacci
from src.avancado.ordenacao import bubble_sort, ordenacao_eficiente
from src.basico.calculadora_media import calcular_media
from src.basico.tabuada import gerar_tabuada
from src.basico.verificador_par import eh_par
from src.intermediario.contador_frequencia import contar_palavras
from src.intermediario.palindromo import eh_palindromo
from src.intermediario.segundo_maior import segundo_maior
from src.intermediario.validador_senha import validar_senha

MENU = """\n=== Laboratório de Algoritmos com Python e GitHub Copilot ===
1. Verificar par ou ímpar
2. Calcular média
3. Gerar tabuada
4. Verificar palíndromo
5. Contar frequência de palavras
6. Encontrar segundo maior número
7. Validar senha
8. Realizar busca binária
9. Ordenar valores
10. Gerar Fibonacci
11. Analisar texto
0. Sair"""


def _numeros(mensagem: str) -> list[float]:
    return [float(item.strip()) for item in input(mensagem).split(",") if item.strip()]


def _paridade() -> None:
    numero = int(input("Número inteiro: "))
    print("par" if eh_par(numero) else "ímpar")


def _media() -> None:
    print(f"Média: {calcular_media(_numeros('Notas separadas por vírgula: ')):.2f}")


def _tabuada() -> None:
    print("\n".join(gerar_tabuada(int(input("Número inteiro: ")))))


def _palindromo() -> None:
    print("É palíndromo." if eh_palindromo(input("Texto: ")) else "Não é palíndromo.")


def _frequencia() -> None:
    print(contar_palavras(input("Texto: ")))


def _segundo() -> None:
    print(f"Segundo maior: {segundo_maior(_numeros('Números separados por vírgula: '))}")


def _senha() -> None:
    valida, problemas = validar_senha(input("Senha: "))
    print("Senha válida." if valida else "Senha inválida: " + "; ".join(problemas))


def _busca() -> None:
    valores = _numeros("Números crescentes separados por vírgula: ")
    print(f"Índice: {busca_binaria(valores, float(input('Valor procurado: ')))}")


def _ordenar() -> None:
    valores = _numeros("Números separados por vírgula: ")
    metodo = input("Método (1 = bubble sort; 2 = sorted): ").strip()
    print(bubble_sort(valores) if metodo == "1" else ordenacao_eficiente(valores))


def _fibonacci() -> None:
    print(fibonacci(int(input("Quantidade de termos: "))))


def _analisar() -> None:
    print(analisar_texto(input("Texto: ")))


ACOES: dict[str, Callable[[], None]] = {
    "1": _paridade,
    "2": _media,
    "3": _tabuada,
    "4": _palindromo,
    "5": _frequencia,
    "6": _segundo,
    "7": _senha,
    "8": _busca,
    "9": _ordenar,
    "10": _fibonacci,
    "11": _analisar,
}


def main() -> None:
    """Exibe o menu até a escolha de saída; erros de entrada não encerram o programa."""
    while True:
        print(MENU)
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "0":
            print("Até a próxima!")
            return
        acao = ACOES.get(opcao)
        if acao is None:
            print("Opção inválida. Escolha um número do menu.")
            continue
        try:
            acao()
        except (TypeError, ValueError) as erro:
            print(f"Entrada inválida: {erro}")


if __name__ == "__main__":
    main()
