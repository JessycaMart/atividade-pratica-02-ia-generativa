import string

def validar_senha(senha: str) -> bool:
    """
    Verifica se a senha atende aos critérios mínimos de segurança:
    - possui no mínimo 8 caracteres;
    - contém pelo menos uma letra maiúscula;
    - contém pelo menos uma letra minúscula;
    - contém pelo menos um número;
    - contém pelo menos um caractere especial (pontuação).

    Retorna True se todos os critérios forem atendidos, caso contrário False.

    Exemplos (doctest):
    >>> validar_senha("Abcdef1!")
    True
    >>> validar_senha("abcdef1!")
    False
    >>> validar_senha("ABCDEF1!")
    False
    >>> validar_senha("Abcdefgh")
    False
    """
    if not isinstance(senha, str):
        return False

    if len(senha) < 8:
        return False

    has_upper = any(c.isupper() for c in senha)
    has_lower = any(c.islower() for c in senha)
    has_digit = any(c.isdigit() for c in senha)
    special_chars = set(string.punctuation)
    has_special = any(c in special_chars for c in senha)

    return all((has_upper, has_lower, has_digit, has_special))


if __name__ == "__main__":
    # Exemplos de teste (pelo menos 4)
    casos = [
        ("Abcdef1!", True),    # válido: tem maiúscula, minúscula, número, especial, 8 chars
        ("Abc!2345", True),    # válido
        ("abcdef1!", False),   # inválido: sem maiúscula
        ("ABCDEF1!", False),   # inválido: sem minúscula
        ("Abcdefgh", False),   # inválido: sem número e sem especial
        ("Ab1!", False),       # inválido: muito curta
    ]

    for senha, esperado in casos:
        resultado = validar_senha(senha)
        print(f"{senha!r}: {resultado} (esperado: {esperado})")
        assert resultado == esperado

    print("Todos os testes passaram.")