from PIL import Image, ImageDraw, ImageFont
slovar = {"новый год": "new_year.jpg", "яблочный спас": "apple_help.jpg", "день денег": "money.jpg"}
prazdnik = input("По какому поводу открыточка: ").lower().strip()
imya = input("Кого поздравляем: ")
if prazdnik in slovar:
    prz = slovar.get(prazdnik)
    img = Image.open(prz)
    img_rgba = img.convert("RGBA")
    layer = Image.new("RGBA", img_rgba.size, (0, 0, 0, 0))
    pen = ImageDraw.Draw(layer)
    pen.text(
        (50, 50),
        f"{imya}, поздравляю!",
        fill = (255, 255, 255, 255),
        font = ImageFont.truetype("arialbd.ttf", 40)
    )
    pen.text(
        (50, 300),
        f"{imya}, поздравляю!",
        fill=(0, 255, 255, 255),
        font=ImageFont.truetype("timesbd.ttf", 40)
    )
    pen.text(
        (50, 500),
        f"{imya}, поздравляю!",
        fill=(0, 255, 0, 255),
        font=ImageFont.truetype("comicbd.ttf", 40)
    )
    gotovo = Image.alpha_composite(img_rgba, layer)
    gotovo.save("otkritka.png")
else:
    print("К сожалению для такого праздника открытки нет :(")