tal_str = input("Ange tal, separerade med mellanslag: ")
tal_lista_str = tal_str.split() # lista av talen där varje element är en str

tal_lista = []
for e in tal_lista_str:
    tal_lista.append(int(e))

printade_tal = []

for tal in tal_lista:
    if not tal in printade_tal:
        print(tal, end=" ")
        printade_tal.append(tal)

print()
