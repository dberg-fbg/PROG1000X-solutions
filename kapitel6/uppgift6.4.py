tal_str = input("Mata flera tal(skilj med mellanslag): ").strip()
tal = tal_str.split(" ") # lista av strängar

# konvertera alla talen till integers
for i, e in enumerate(tal):
    tal[i] = int(e)

tal_without_zeros = []
for t in tal:
    if t != 0:
        tal_without_zeros.append(t)

print(tal_without_zeros)

# Radera inte element vid iteration.
# Nedanstående kod kommer att crasha.
# for i in range(0, len(tal)):
#     if tal[i] == 0:
#         del tal[i]
# print(tal)
