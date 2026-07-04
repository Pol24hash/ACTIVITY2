import board
import digitalio
import time
import adafruit_ssd1306
from PIL import Image, ImageDraw, ImageFont
from datetime import datetime

# Initialize I2C and OLED display
i2c = board.I2C()
WIDTH = 128
HEIGHT = 64
oled = adafruit_ssd1306.SSD1306_I2C(WIDTH, HEIGHT, i2c, addr=0x3C)

# Initialize Ultrasonic Sensor (GPIO 17 for Trigger, GPIO 27 for Echo)
trigger = digitalio.DigitalInOut(board.D17)  # Trigger pin
echo = digitalio.DigitalInOut(board.D27)     # Echo pin
trigger.direction = digitalio.Direction.OUTPUT
echo.direction = digitalio.Direction.INPUT

# Create image for OLED and prepare drawing
image = Image.new("1", (oled.width, oled.height))
draw = ImageDraw.Draw(image)
font = ImageFont.load_default()

# Function to get distance from ultrasonic sensor (in cm)
def get_distance():
    trigger.value = True
    time.sleep(0.00001)  # Trigger pulse width
    trigger.value = False

    # Wait for echo response
    pulse_start = time.time()
    while echo.value == False:
        pulse_start = time.time()
    while echo.value == True:
        pulse_end = time.time()

    # Calculate distance
    pulse_duration = pulse_end - pulse_start
    distance_cm = pulse_duration * 17150  # Convert to cm

    return int(distance_cm)  # Return whole number cm

# Main loop
while True:
    # Get current date and time
    now = datetime.now()
    current_time = now.strftime("%I:%M:%S %p")  # 12-hour format with AM/PM
    current_date = now.strftime("%m/%d/%Y")  # MM/DD/YYYY format

    # Get ultrasonic sensor reading
    distance = get_distance()

    # Clear the OLED display
    draw.rectangle((0, 0, WIDTH, HEIGHT), outline=0, fill=0)

    # Display Date and Time
    draw.text((10, 0), current_date, font=font, fill=255)
    draw.text((10, 10), current_time, font=font, fill=255)

    # Display Ultrasonic Distance in cm
    draw.text((10, 30), "Distance:", font=font, fill=255)
    draw.text((10, 45), f"{distance} cm", font=font, fill=255)

    # Update OLED screen
    oled.image(image)
    oled.show()

    # Delay to control refresh rate (adjust if needed)
    time.sleep(1)
