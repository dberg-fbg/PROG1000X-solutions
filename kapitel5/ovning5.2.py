import datetime

today_date = datetime.datetime.now().date()
today_date_str = str(today_date)

person_nr = input("Mata in ditt personnummer(10 siffor): ")

assert len(person_nr) == 10

if person_nr[:-4] == today_date_str.replace("-", "")[2:]:
    print("GRATTIS!!!!")
else:
    print("Ej grattis")
