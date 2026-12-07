# list comprehension, nej vi har inte gått igenom det
# men man kan lära sig det på egen hand eller 
# läsa in talen som i föregående uppgifter
tal = [int(e) for e in input("Mata in dina tal: ").split()] 
tal.sort()

print(f"Sorterade tal: {tal}")

middle = len(tal) // 2
if len(tal) % 2 == 0:
    median = (tal[middle - 1] + tal[middle]) / 2
else:
    median = tal[middle]
print(f"{median=}")
