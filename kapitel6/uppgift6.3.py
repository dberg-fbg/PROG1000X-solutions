import random
tal = []
for i in range(0, 100):
    tal.append(random.randint(1, 1000))

tal.sort()
minsta = tal[0]
storsta = tal[-1]
medel = sum(tal)/len(tal)

print(f"{minsta=}, {storsta}, {medel}")


