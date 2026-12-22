source = "1+2"

tokens = []

for char in source:
    if "0" <= char <= "9":
        tokens.append(("NUMBER", char))
    elif char == "+":
        tokens.append(("PLUS", char))

print(tokens)
