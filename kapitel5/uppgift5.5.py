
s = input("Skriv en text: ")

for i in range(0, len(s)):
    c = s[i]
    if c == " " or c == "\t":
        print(f"Första vita tecken finns på plats nr {i}")
        break
else:
    print("Inget vitt tecken")
