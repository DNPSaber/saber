source = "124+2311+48548"

tokens = []
chars = ""

for char in source:
    if "0" <= char <= "9":
        chars += char
    elif char == "+":
        tokens.append(("NUMBER", chars))
        chars = ""
        tokens.append(("PLUS", char))

if chars != "":
    tokens.append(("NUMBER", chars))

print(tokens)
