import string


def validar_senha(senha: str) -> bool:
    """
    Valida se a senha atende aos critérios mínimos de segurança.

    A senha deve possuir no mínimo 8 caracteres e conter pelo menos:
    uma letra maiúscula, uma letra minúscula, um número e um caractere
    especial (pontuação).

    Args:
        senha: Texto da senha a ser validada.

    Returns:
        True se todos os critérios forem atendidos; False caso contrário.

    Exemplos:
        >>> validar_senha("Abcdef1!")
        True
        >>> validar_senha("abcdef1!")
        False
        >>> validar_senha("ABCDEF1!")
        False
        >>> validar_senha("Abcdefgh")
        False
    """
    if len(senha) < 8:
        return False

    tem_maiuscula = any(c.isupper() for c in senha)
    tem_minuscula = any(c.islower() for c in senha)
    tem_numero = any(c.isdigit() for c in senha)
    tem_especial = any(c in string.punctuation for c in senha)

    return tem_maiuscula and tem_minuscula and tem_numero and tem_especial


if __name__ == "__main__":
    casos_teste = [
        ("Abcdef1!", True),
        ("Senha@123", True),
        ("abcdef1!", False),
        ("ABCDEF1!", False),
        ("Abcdefgh", False),
        ("Ab1!", False),
    ]

    for senha, esperado in casos_teste:
        resultado = validar_senha(senha)
        print(f"{senha!r}: {resultado} (esperado: {esperado})")
        assert resultado == esperado

    print("Todos os testes passaram.")
