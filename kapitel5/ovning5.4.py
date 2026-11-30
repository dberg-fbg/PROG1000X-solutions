
text = input("Mata in en mening: ")
konsonanter = "bcdfghjklmnpqrstvwxz"

for c in text:
    result = c + "o" + c.lower() if c.lower() in konsonanter else c
    print(result, end="")
print()
