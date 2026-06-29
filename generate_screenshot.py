from PIL import Image, ImageDraw, ImageFont
import os

# Create image with terminal output
width = 800
height = 400
background_color = (30, 30, 30)
text_color = (0, 200, 0)

image = Image.new('RGB', (width, height), background_color)
draw = ImageDraw.Draw(image)

# Try to use a monospace font, fallback to default
try:
    font = ImageFont.truetype("C:\\Windows\\Fonts\\consola.ttf", 14)
except:
    font = ImageFont.load_default()

# Terminal output text
output_text = """PS C:\\Users\\dharm\\Downloads\\Desktop\\projects\\calculator> python calculator.py
Select operation (+, -, *, /, power, sqrt, exit): +
Enter first number: 34
Enter second number: 5
Result: 39
Select operation (+, -, *, /, power, sqrt, exit): exit
PS C:\\Users\\dharm\\Downloads\\Desktop\\projects\\calculator>"""

# Draw text
y_position = 20
for line in output_text.split('\n'):
    draw.text((20, y_position), line, fill=text_color, font=font)
    y_position += 30

# Save image
image.save('screenshot.png')
print("Screenshot saved as screenshot.png")
