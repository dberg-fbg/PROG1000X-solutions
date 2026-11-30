s = input("Skriv en text: ")
i = 0
sista = 0 #indexet av sista vita tecknet

for c in s:
    if c == " " or c == "\t":
        sista = i
    i += 1

if i < len(s):
    print(f"Första vita tecken finns på plats nr {i}")
    print(f"sista vita tecknet finns på plats {s[sista]}")
else:
    print("Inget vitt tecken")
        


