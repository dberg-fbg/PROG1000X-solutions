print("skriv en matris rad för rad. ")

m = []
while True:
    s = input("? ")
    if s == '':
        break
    ls = s.split(",")
    rad = []
    for e in ls:
        rad.append(float(e))
    
    m.append(rad)

print(m)

