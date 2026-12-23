from lexer import Token, tokenize


def parse(tokens: list[Token]):
    position = 0
    i = len(tokens) - 1
    if position > i:
        raise SyntaxError("期望 PRINT")

    token = tokens[position]

    if token.text != "PRINT":
        raise SyntaxError("期望 PRINT")

    position += 1

    if position > i:
        raise SyntaxError("期望 NUMBER")

    token = tokens[position]

    if token.text != "NUMBER":
        raise SyntaxError("期望 NUMBER")
    position += 1
    if position > i:
        raise SyntaxError("期望 SEMICOLON")
    token = tokens[position]
    if token.text != "SEMICOLON":
        raise SyntaxError("期望 SEMICOLON")
    if position != i:
        raise SyntaxError("存在多余 token")


if __name__ == "__main__":
    source = "print 123;"
    tokens = tokenize(source)
    parse(tokens)
