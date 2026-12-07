u = [float(e) for e in input("Mata in talen: ").split()]
v = [float(e) for e in input("Mata in talen: ").split()]

assert len(u) == len(v)

s = 0
for i in range(len(u)):
    s = u[i] * v[i]

if s == 0:
    print("ortogonala")
else: 
    print("ej ortogonala")






