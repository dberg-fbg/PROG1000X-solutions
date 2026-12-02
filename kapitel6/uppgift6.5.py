namn = []
pris = []
while True:
    s = input("Namn och pris för ett kort: ")
    if s == "":
        break
    
    part = s.rpartition(" ")
    namn.append(part[0].strip())
    pris.append(float(part[-1].strip()))

m = min(pris)
k = pris.index(m)

print(f"{namn[k]} är billigast")
print(f"Kostnad: {m:1.2f} kr/månad")


