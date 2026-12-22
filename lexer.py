from pathlib import Path
from dataclasses import dataclass


@dataclass
class Token:
    text: str
    lexeme: str
    line: int


def tokenize(source: str) -> list[Token]:
    def type_keyword_check(num, chars):
        if num == 0:
            pass
        elif num == 1:
            if chars in keywords:
                tokens.append(Token(keywords[chars], chars, lines))
            else:
                tokens.append(Token("IDENTIFIER", chars, lines))
        elif num == 2:
            tokens.append(Token("NUMBER", chars, lines))

    tokens: list[Token] = []
    chars = ""
    typeTag = 0

    keywords = {
        "print": "PRINT",
    }

    quotes = {
        '"': '"',
        "'": "'",
        "“": "”",
        "‘": "’"
    }

    endQuote = None

    escapeMap = {
        "n": "\n",
        "\\": "\\",
        '"': '"',
        "'": "'"
    }

    escapeNext = False

    lines = 1

    for char in source:
        if endQuote is not None:
            if escapeNext:
                chars += escapeMap[char]
                escapeNext = False
            elif char == "\\":
                escapeNext = True
            elif char == endQuote:
                endQuote = None
                tokens.append(Token("STRING", chars, lines))
                chars = ""
                typeTag = 0
            else:
                chars += char
        else:
            if "0" <= char <= "9":
                typeTag = 2
                chars += char
            elif "a" <= char <= "z" or "A" <= char <= "Z":
                typeTag = 1
                chars += char
            elif char == "+":
                type_keyword_check(typeTag, chars)
                chars = ""
                typeTag = 0
                tokens.append(Token("PLUS", char, lines))
            elif char == "-":
                type_keyword_check(typeTag, chars)
                chars = ""
                typeTag = 0
                tokens.append(Token("MINUS", char, lines))
            elif char in quotes:
                type_keyword_check(typeTag, chars)
                chars = ""
                endQuote = quotes[char]
                typeTag = 0
            elif char.isspace() or char in (";", "；"):
                type_keyword_check(typeTag, chars)
                chars = ""
                typeTag = 0

                if char in (";", "；"):
                    tokens.append(Token("SEMICOLON", char, lines))

        if char == "\n":
            lines += 1

    if chars != "":
        type_keyword_check(typeTag, chars)

    return tokens


def main(path: Path):
    source = Path(path).read_text(encoding="utf-8")
    return tokenize(source)
