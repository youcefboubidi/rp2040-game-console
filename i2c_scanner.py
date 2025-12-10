# i2c_scanner.py
import machine

# --- Use the exact same pins as your config.py ---
SCL_PIN = 3
SDA_PIN = 2
# ------------------------------------------------

i2c = machine.I2C(1, scl=machine.Pin(SCL_PIN), sda=machine.Pin(SDA_PIN))

print('I2C scanner running...')
devices = i2c.scan()

if len(devices) == 0:
    print('No I2C devices found!')
else:
    print('I2C devices found at:')
    for device in devices:
        print(hex(device))  # Print the address in hexadecimal