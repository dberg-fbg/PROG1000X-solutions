
person_nr = input("Skriv in ett personnummer: ")

gender_digit = int(person_nr[-2])
if gender_digit % 2 == 0:
    print("Personen är en kvinna")
else: 
    print("Personen är en man")

