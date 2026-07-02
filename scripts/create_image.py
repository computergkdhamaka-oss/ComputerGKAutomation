from PIL import Image, ImageDraw, ImageFont

template = Image.open(r"../templates/template.png")

draw = ImageDraw.Draw(template)

font_question = ImageFont.truetype(
    r"C:\Windows\Fonts\LeelaUIb.ttf", 58
)

font_option = ImageFont.truetype(
    r"C:\Windows\Fonts\LeelaUIb.ttf", 48
)

question = "माउस का उपयोग किस लिए होता है?"

a = "Pointing"
b = "Printing"
c = "Saving"
d = "Scanning"

draw.text((120, 420), question, fill="black", font=font_question)

draw.text((270, 900), a, fill="black", font=font_option)
draw.text((270, 1070), b, fill="black", font=font_option)
draw.text((270, 1240), c, fill="black", font=font_option)
draw.text((270, 1410), d, fill="black", font=font_option)

template.save(r"../temp/test_question.png")

print("Image created successfully!")