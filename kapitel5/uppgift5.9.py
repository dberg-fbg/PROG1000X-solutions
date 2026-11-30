text = input("Skriv in en text: ")

# testa på 
#- 'Never odd or even'
#- 'Was it a car or a cat I saw'

text_replaced = text.replace(" ", "").lower()
text_reversed = text_replaced[::-1]

if text_replaced == text_reversed:
    print("Texten är ett palindrom")
else:
    print("Texten är inte ett palindrom")


