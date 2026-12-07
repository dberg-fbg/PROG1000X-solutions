tal_str = input("Ange tal, separerade med mellanslag: ")
tal_lista_str = tal_str.split() # lista av talen där varje element är en str

tal_lista = []
for e in tal_lista_str:
    tal_lista.append(int(e))


medel = 0
for tal in tal_lista:
    medel += tal

medel /= len(tal_lista) # sum(tal_lista) / len(tal_lista) funkar också
print(f"Medelvärdet: {medel: 0.2f}")
for i, tal in enumerate(tal_lista):
    if tal > medel:
        print(f"Station {i + 1} har temperatur {tal} som är större än medeln")


