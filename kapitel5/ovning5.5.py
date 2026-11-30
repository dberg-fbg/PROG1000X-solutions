
rovar_sprak = input("Mata in en mening på rövarspråk: ")
konsonanter = "bcdfghjklmnpqrstvwxz"

i = 0
while i < len(rovar_sprak):
    c = rovar_sprak[i]
    if c.lower() in konsonanter:
        if i < len(rovar_sprak) - 2: # inte nödvändigt men crashar ifall programmet inte är riktig rövarspråk
            assert rovar_sprak[i + 1].lower() == "o"
        i += 3
    else:
        i += 1

    print(c, end="")
print()


