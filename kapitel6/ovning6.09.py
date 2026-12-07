from math import sqrt

vector = [float(e) for e in input("Mata in talen: ").split()] # se föregående uppgifter på hur du läser in tal
vector_len = sqrt(sum([v * v for v in vector]))

print(f"|v| = {vector_len}")

