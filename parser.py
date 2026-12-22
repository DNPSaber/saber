from lexer import Token, tokenize


def parse(tokens: list[Token]):
    position = 0


if __name__ == "__main__":
    source = "print 123;"
    tokens = tokenize(source)
    parse(tokens)
