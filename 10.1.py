from PIL import Image
img = Image.open("sample.png")
crop_img = img.crop((159, 108, 501, 493))
crop_img.save("crop_sample.png")