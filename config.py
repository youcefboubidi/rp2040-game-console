# config.py
"""
Hardware configuration and global constants.
Initializes display and button objects for the project.
"""
import machine
import ssd1306  # <-- MODIFIED: Import the correct driver
# import sh1106 # <-- Not needed

# --- Screen Configuration ---
SCREEN_WIDTH = 128
SCREEN_HEIGHT = 64
CHAR_WIDTH = 8  # Common character width for the default font

# --- Hardware Pin Configuration ---
SCL_PIN = 3
SDA_PIN = 2
BUTTON_PINS = {
    'down': 18,
    'left': 16,
    'right': 19,
    'up': 17,
    'select': 4
}

# --- Initialized Hardware Objects ---
# These are initialized here so they can be imported and used by other modules.
try:
    i2c = machine.I2C(1, scl=machine.Pin(SCL_PIN), sda=machine.Pin(SDA_PIN))
    
    # --- MODIFIED: Initialize using the SSD1306 driver ---
    display = ssd1306.SSD1306_I2C(SCREEN_WIDTH, SCREEN_HEIGHT, i2c)
    display.rotate(False)
    buttons = {name: machine.Pin(pin, machine.Pin.IN, machine.Pin.PULL_DOWN) for name, pin in BUTTON_PINS.items()}
except Exception as e:
    print(f"Error initializing hardware: {e}")
    display = None
    buttons = {}