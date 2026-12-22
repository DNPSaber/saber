source = "13 + 35-541"

tokens = []
chars = ""

for char in source:
    if "0" <= char <= "9":
        chars += char
    elif char == "+":
        tokens.append(("NUMBER", chars))
        chars = ""
        tokens.append(("PLUS", char))
    elif char == "-":
        tokens.append(("NUMBER", chars))
        chars = ""
        tokens.append(("SUBTRACT", char))
    elif char == " ":
        continue

if chars != "":
    tokens.append(("NUMBER", chars))

print(tokens)
