"""Validação básica de senha — tempo O(n), espaço O(1)."""


def validar_senha(senha: str, tamanho_minimo: int = 8) -> tuple[bool, list[str]]:
    """Valida tamanho e presença de maiúscula, minúscula, número e símbolo.

    Exemplo: ``validar_senha('Segura#1')[0] is True``.
    """
    if not isinstance(senha, str):
        raise TypeError("senha deve ser uma string")
    if isinstance(tamanho_minimo, bool) or not isinstance(tamanho_minimo, int):
        raise TypeError("tamanho_minimo deve ser inteiro")
    if tamanho_minimo < 1:
        raise ValueError("tamanho_minimo deve ser positivo")
    regras = [
        (len(senha) >= tamanho_minimo, f"use ao menos {tamanho_minimo} caracteres"),
        (any(c.isupper() for c in senha), "inclua uma letra maiúscula"),
        (any(c.islower() for c in senha), "inclua uma letra minúscula"),
        (any(c.isdigit() for c in senha), "inclua um número"),
        (any(not c.isalnum() and not c.isspace() for c in senha), "inclua um símbolo"),
        (not any(c.isspace() for c in senha), "não use espaços"),
    ]
    problemas = [mensagem for passou, mensagem in regras if not passou]
    return not problemas, problemas
