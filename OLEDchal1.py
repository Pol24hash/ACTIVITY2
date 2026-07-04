import board
import time
from PIL import Image, ImageDraw, ImageFont
import adafruit_ssd1306

# Initialize OLED display dimensions
WIDTH = 128
HEIGHT = 64

# Set up I2C communication with the OLED display
i2c = board.I2C()
oled = adafruit_ssd1306.SSD1306_I2C(WIDTH, HEIGHT, i2c, addr=0x3C)

# Clear the OLED display
oled.fill(0)
oled.show()

# Create a new image with 1-bit color for drawing
image = Image.new("1", (WIDTH, HEIGHT))
draw = ImageDraw.Draw(image)

# Load the default font
font = ImageFont.load_default()

# Define names list
names = [
    "CASTROVERDE LEMUEL",
    "COLOMA MARTIN",
    "DE BELLIENA CHRISTIAN",
    "ILIGAN KARL MAYONELL",
    "LIPORADA EARL JOSHUA",
    " HOK TUWAH",
    "PCEIT-03-601A"
]

# Calculate text height
line_spacing = 2  # Space between lines
font_height = font.getbbox("A")[3]  # Get height of a single line
total_text_height = (font_height + line_spacing) * len(names)

# Initial y position (starts at bottom)
y_pos = HEIGHT

# Scroll loop
while True:
    # Clear the image buffer
    draw.rectangle((0, 0, WIDTH, HEIGHT), outline=0, fill=0)

    # Draw each name at the correct vertical position
    for i, name in enumerate(names):
        # Calculate text width and center it
        text_width = draw.textbbox((0, 0), name, font=font)[2]
        x = (WIDTH - text_width) // 2  # Center horizontally
        y = y_pos + i * (font_height + line_spacing)
        draw.text((x, y), name, font=font, fill=255)

    # Send the image to the OLED display
    oled.image(image)
    oled.show()

    # Move text upward
    y_pos -= 2  # Adjust speed

    # Reset position when all names scroll out
    if y_pos < -total_text_height:
        y_pos = HEIGHT

    # Delay for smooth scrolling
    time.sleep(0.05)
