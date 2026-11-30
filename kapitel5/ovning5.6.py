text = input("Mata in första meningen: ").replace(" ", "").lower()
text2 = input("Mata in andra meningen: ").replace(" ", "").lower()

for c in text:
    if text.count(c) != text2.count(c):
        print("Texterna är inte ett anagram")
        break
else:
    print("texterna är ett anagram")



