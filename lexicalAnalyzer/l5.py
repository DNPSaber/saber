source = "print 123"

tokens = []
chars = ""
typeTag = 0

keywords = {
    "print": "PRINT",
}


def type_keyword_check(num, chars):
    if num == 0:
        pass
    elif num == 1:
        if chars in keywords:
            tokens.append((keywords[chars], chars))
        else:
            tokens.append(("IDENTIFIER", chars))
    elif num == 2:
        tokens.append(("NUMBER", chars))


for char in source:
    if "0" <= char <= "9":
        typeTag = 2
        chars += char
    elif "a" <= char <= "z" or "A" <= char <= "Z":
        typeTag = 1
        chars += char
    elif char == "+":
        type_keyword_check(typeTag,chars)
        chars = ""
        typeTag = 0
        tokens.append(("PLUS", char))
    elif char == "-":
        type_keyword_check(typeTag,chars)
        chars = ""
        typeTag = 0
        tokens.append(("SUBTRACT", char))
    elif char == " ":
        type_keyword_check(typeTag,chars)
        chars = ""
        typeTag = 0

if chars != "":
    type_keyword_check(typeTag,chars)
    chars = ""
    typeTag = 0

print(tokens)
