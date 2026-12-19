"""Düzenli ifade doğrulaması ve Shunting Yard ile postfix dönüşümü.

Algoritmanın sözde kodu, kabul kriterleri ve örnek çalışma adımları
PROJECT_SPEC.md Bölüm 5.1'de yer alır.
"""

from models import ALPHABET


CONCATENATION = "·"
POSTFIX_OPERATORS = ("*", "+", "?")
BINARY_PRECEDENCE = {"|": 1, CONCATENATION: 2}


def validate_expression(expression: str) -> None:
    """Ham kullanıcı ifadesinin sözdizimini denetler.

    Geçerli girdide None döndürür, geçersiz girdide neden ve orijinal
    ifadedeki bir tabanlı konumu içeren ValueError yükseltir.
    """
    if not expression:
        raise ValueError("Konum 1: Boş düzenli ifade girilemez.")

    open_parentheses = []
    expect_operand = True

    for position, token in enumerate(expression, start=1):
        if token in ALPHABET:
            expect_operand = False
        elif token == "(":
            open_parentheses.append(position)
            expect_operand = True
        elif token == ")":
            if not open_parentheses:
                raise ValueError(f"Konum {position}: Eşleşmeyen kapanış parantezi.")
            if expect_operand:
                raise ValueError(f"Konum {position}: Boş grup veya eksik operand.")
            open_parentheses.pop()
            expect_operand = False
        elif token == "|":
            if expect_operand:
                raise ValueError(f"Konum {position}: Birleşimin sol operandı eksik.")
            expect_operand = True
        elif token in POSTFIX_OPERATORS:
            if expect_operand:
                raise ValueError(f"Konum {position}: {token} operatörünün operandı eksik.")
        else:
            raise ValueError(f"Konum {position}: Geçersiz karakter {token!r}.")

    if open_parentheses:
        raise ValueError(f"Konum {open_parentheses[-1]}: Kapanmamış açılış parantezi.")
    if expect_operand:
        raise ValueError(f"Konum {len(expression)}: Birleşimin sağ operandı eksik.")


def insert_concatenation(expression: str) -> list[str]:
    """Önceden doğrulanmış ham ifadeye örtük birleştirme tokenlerini ekler.

    Örneğin 'a(b|c)' ifadesini ['a', '·', '(', 'b', '|', 'c', ')'] listesine
    dönüştürür. Kullanıcının ham girdisi validate_expression ile denetlenir.
    """
    operand_end = ALPHABET + (")",) + POSTFIX_OPERATORS
    operand_start = ALPHABET + ("(",)
    tokens = []
    previous = None

    for token in expression:
        if previous in operand_end and token in operand_start:
            tokens.append(CONCATENATION)
        tokens.append(token)
        previous = token

    return tokens


def to_postfix(tokens: list[str]) -> list[str]:
    """Doğrulanmış açık birleştirmeli token listesini postfix listeye dönüştürür."""
    output = []
    operators = []

    for token in tokens:
        if token in ALPHABET or token in POSTFIX_OPERATORS:
            # Postfix tekli operatör, tamamlanmış operandının hemen arkasına gelir.
            output.append(token)
        elif token == "(":
            operators.append(token)
        elif token == ")":
            while operators and operators[-1] != "(":
                output.append(operators.pop())
            if not operators:
                raise ValueError("Postfix dönüşümü: Eşleşmeyen kapanış parantezi.")
            operators.pop()
        elif token in BINARY_PRECEDENCE:
            # Eşit öncelikteki ikili operatörler soldan ilişkilendirilir.
            while (
                operators
                and operators[-1] in BINARY_PRECEDENCE
                and BINARY_PRECEDENCE[operators[-1]] >= BINARY_PRECEDENCE[token]
            ):
                output.append(operators.pop())
            operators.append(token)
        else:
            raise ValueError(f"Postfix dönüşümü: Geçersiz token {token!r}.")

    while operators:
        operator = operators.pop()
        if operator == "(":
            raise ValueError("Postfix dönüşümü: Kapanmamış parantez.")
        output.append(operator)

    return output


def parse_regex(expression: str) -> list[str]:
    """Üç ayrıştırma adımını sırayla çağırır ve postfix token listesini döndürür."""
    validate_expression(expression)
    tokens = insert_concatenation(expression)
    return to_postfix(tokens)
