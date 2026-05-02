from PIL import Image
slovar = {"новый год": "new_year.jpg", "яблочный спас": "apple_help.jpg", "день денег": "money.jpg"}
prazdnik = input("По какому поводу открыточка: ").lower().strip()
if prazdnik in slovar:
    prz = slovar.get(prazdnik)
    img = Image.open(prz)
    img.show()
else:
    print("К сожалению для такого праздника открытки нет :(")