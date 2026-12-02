n = int(input("Mata in antalet tal som ska skapas: "))

# Lösning 1
tal = [2]
for i in range(1, 10):
    prev = tal[i - 1]
    tal.append(3 * prev)

# Lösning 2
tal2 = []
for i in range(0, n):
    tal2.append(i * (3 ** i))





