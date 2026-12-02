# strip tar bort radbrytningen
tal_str = input("Mata flera tal(skilj med mellanslag): ").strip()

tal = tal_str.split(" ")
antal_negativa = 0
for t in tal:
    if int(t) < 0:
        antal_negativa += 1

print(antal_negativa)


