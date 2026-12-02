n = int(input("Ange dimensionen av tabellen: "))
a = []
for i in range(0, n):
    a.append([]) # lägger till en ny tom rad
    for j in range(0, i + 1):
        a[i].append((i + 1) * (j + 1))


for i in range(0, len(a)):
    for j in range(0 , len(a[i])):
        print(f"{a[i][j]:>3}", end="")
        if j + 1 < len(a[i]): # inte nödvändigt men blir finare utskrift
            print(", ", end="")

    print()



