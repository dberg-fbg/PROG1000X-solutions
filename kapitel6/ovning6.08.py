elever = []
resultat = []

print("Mata in 'avsluta' som elevnamn för att sluta läsa in elevers resultat")
while True:
    namn = input("Mata in elevens namn: ")
    if namn == "avsluta": break

    elever.append(namn)
    poang_str = input(f"Mata in {namn}'s resultat (separerade med mellanslag): ")

    poang_tal = []
    for e in poang_str.split():
        poang_tal.append(int(e))
    
    resultat.append(poang_tal)

total_poang = 0
antal_resultat = 0
for i, elev in enumerate(elever):
    print(f"{elev} fick i genomsnitt {sum(resultat[i])/len(resultat[i])} poäng")
    total_poang += sum(resultat[i])
    antal_resultat += len(resultat[i])

print(f"Totala genomsnittliga poängen: {total_poang / antal_resultat}")

