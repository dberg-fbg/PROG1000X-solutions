text = input("Skriv in en text: ")

if text[0] == text[-1]:
    print("Första och sista karaktären är samma")
else:
    print("Första och sista karaktären är INTE samma")

# Version 2 
# text = input("Skriv in en text: ")
#
# if text[0] == text[len(text) - 1]:
#     print("Första och sista karaktären är samma")
# else:
#     print("Första och sista karaktären är inte samma")
