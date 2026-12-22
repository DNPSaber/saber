from pathlib import Path
from dataclasses import dataclass
from typing import List

source = Path("hello.ds").read_text(encoding="utf-8")


@dataclass
class Token:
    text: str
    lexeme: str
    line: int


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


for char in source:
    if endQuote is not None:
        if escapeNext:
            chars += escapeMap[char]
            escapeNext = False
        elif char == "\\":
            escapeNext = True
        elif char == endQuote:
            endQuote = None
            tokens.append(("STRING", chars))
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
            tokens.append(("PLUS", char))
        elif char == "-":
            type_keyword_check(typeTag, chars)
            chars = ""
            typeTag = 0
            tokens.append(("MINUS", char))
        elif char == " ":
            type_keyword_check(typeTag, chars)
            chars = ""
            typeTag = 0
        elif char in quotes:
            type_keyword_check(typeTag, chars)
            chars = ""
            endQuote = quotes[char]
            typeTag = 0

if chars != "":
    type_keyword_check(typeTag, chars)
    chars = ""
    typeTag = 0
