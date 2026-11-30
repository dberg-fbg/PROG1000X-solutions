
svenskt_datum = input("Mata in ett svenskt datum (åååå-mm-dd): ")
year = svenskt_datum[:4]
month = svenskt_datum[5:7]
day = svenskt_datum[8:]

amerikanskt_datum = month + "/" + day + "/" + year[2:]

print(f"Amerikanskt datum: {amerikanskt_datum}")

