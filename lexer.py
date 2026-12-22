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

    symbols = {
        "+": "PLUS",
        "-": "MINUS",
        "(": "LEFT_PAREN",
        "（": "LEFT_PAREN",
        ")": "RIGHT_PAREN",
        "）": "RIGHT_PAREN",
        "[": "LEFT_BRACKET",
        "]": "RIGHT_BRACKET",
        "{": "LEFT_BRACE",
        "}": "RIGHT_BRACE",
        ";": "SEMICOLON",
        "；": "SEMICOLON"
    }

    lines = 1

    for char in source:
        if endQuote is not None:
            if escapeNext:
                if char == "\n":
                    raise SyntaxError(
                        f"第 {lines} 行出现不完整的转义序列"
                    )

                if char not in escapeMap:
                    raise SyntaxError(
                        f"第 {lines} 行出现未知转义序列 '\\{char}'"
                    )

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
            elif char in symbols:
                type_keyword_check(typeTag, chars)
                chars = ""
                typeTag = 0
                tokens.append(Token(symbols[char], char, lines))
            elif char in quotes:
                type_keyword_check(typeTag, chars)
                chars = ""
                endQuote = quotes[char]
                typeTag = 0
            elif char.isspace():
                type_keyword_check(typeTag, chars)
                chars = ""
                typeTag = 0
            else:
                raise SyntaxError(
                    f"第 {lines} 行出现无法识别的字符 '{char}'"
                )

        if char == "\n":
            lines += 1

    if escapeNext:
        raise SyntaxError(
            f"第 {lines} 行出现不完整的转义序列"
        )

    if endQuote is not None:
        raise SyntaxError(
            f"第 {lines} 行字符串未闭合，缺少 {endQuote}"
        )

    if chars:
        type_keyword_check(typeTag, chars)

    return tokens


def main(path: Path):
    source = Path(path).read_text(encoding="utf-8")
    return tokenize(source)


if __name__ == "__main__":
    print(main(Path("hello.ds")))
