person_nr = "561231-4913"# input("Mata in ett personnummer: ")
assert len(person_nr) == 11
assert person_nr[-5] == "-"

control_sum = 0
even = True
for c in person_nr[:-1]:
    if c == "-":
        continue
    
    multiplier = 2 if even else 1
    even = not even

    res = multiplier * int(c)
    if res >= 10:
        for digit in str(res):
            control_sum += int(digit)
    else:
        control_sum += int(res)

rest = control_sum % 10
control_digit = 0 if rest == 0 else 10 - rest
print(control_digit)
