t = tuple(input("Mata in en tuple (separerad med mellanslag): ").split())
l = list(input("Mata in en lista (separerad med mellanslag): ").split())

if len(t) == len(l):
    for i in range(len(t)):
        if t[i] != l[i]:
            print("OLIKA!")
            break
    else:
        print("LIKA!")

else: 
    print("Olika!")
