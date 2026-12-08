from machine import Pin, I2C, PWM
from vl53l1x import VL53L1X
import neopixel
import time
import math
import struct
import sys
import select

# Hardware Setup

i2c = I2C(0, sda=Pin(8), scl=Pin(9),
          freq=100000)

# Distance sensor
distance_sensor = VL53L1X(i2c)

# Ambient light sensor
LIGHT = 0x10
i2c.writeto_mem(LIGHT, 0x00, b'\x00\x00')

# IMU sensor
IMU = 0x6B
i2c.writeto_mem(IMU, 0x12, b'\x44')
i2c.writeto_mem(IMU, 0x10, b'\x40')
i2c.writeto_mem(IMU, 0x11, b'\x40')

# RGB headlight
led = neopixel.NeoPixel(Pin(46), 1)
led[0] = (50, 5, 30)
led.write()

# Servo rudder
servo = PWM(Pin(7), freq=50)
servo.duty_u16(4915)

rudder_status = "CENTER"
headlight_status = "OFF"

time.sleep(0.2)

# Distance Sensor

def read_distance():
    return distance_sensor.read()

# Light Sensor

def read_light():
    data = i2c.readfrom_mem(LIGHT, 0x04, 2)
    raw = int.from_bytes(data, "little")
    return raw * 0.0576

# IMU Sensor

def read_imu():

    data = i2c.readfrom_mem(IMU, 0x28, 6)
    ax, ay, az = struct.unpack("<hhh", data)

    tilt = math.degrees(
        math.atan2(math.sqrt(ax*ax + ay*ay),
                   abs(az))
    )

    if tilt > 30:
        tilt_status = "TILTED"
    else:
        tilt_status = "LEVEL"

    data = i2c.readfrom_mem(IMU, 0x22, 6)
    gx, gy, gz = struct.unpack("<hhh", data)

    rotation = max(abs(gx), abs(gy), abs(gz))
    rotation = rotation * 0.00875

    if rotation > 20:
        rotation_status = "ROTATING"
    else:
        rotation_status = "STATIONARY"

    return tilt, tilt_status, rotation_status

# Command Controls

def process_command(command):

    global rudder_status
    global headlight_status

    command = command.strip().upper()

    if command == "LEFT":
        servo.duty_u16(3300)
        rudder_status = "LEFT"
        print("SUCCESS: Rudder LEFT")

    elif command == "CENTER":
        servo.duty_u16(4915)
        rudder_status = "CENTER"
        print("SUCCESS: Rudder CENTER")

    elif command == "RIGHT":
        servo.duty_u16(6500)
        rudder_status = "RIGHT"
        print("SUCCESS: Rudder RIGHT")

    elif command == "ON":
        led[0] = (50, 50, 50)
        led.write()
        headlight_status = "ON"
        print("SUCCESS: Headlight ON")

    elif command == "OFF":
        led[0] = (0, 0, 0)
        led.write()
        headlight_status = "OFF"
        print("SUCCESS: Headlight OFF")

    elif command != "":
        print("ERROR: Invalid command:", command)

# Non-blocking Command Input

poll = select.poll()
poll.register(sys.stdin, select.POLLIN)

command_buffer = ""

# Startup Message

print("==============================")
print("UNDERWATER ROVER CONTROL SYSTEM")
print("==============================")
print("System ready!")
print("Commands: LEFT, CENTER, RIGHT")
print("Headlight commands: ON, OFF")
print("==============================")

last_update = time.ticks_ms()
last_rotation = "STATIONARY"

# Main Loop

while True:

    # Check for incoming commands
    while poll.poll(0):

        char = sys.stdin.read(1)

        if char == "\n" or char == "\r":

            if command_buffer.strip():
                process_command(command_buffer)

            command_buffer = ""

        elif char == "\x08" or char == "\x7f":
            command_buffer = command_buffer[:-1]

        else:
            command_buffer += char

    # Read IMU continuously
    tilt, tilt_status, rotation_status = read_imu()

    # Detect physical rotation
    if rotation_status == "ROTATING":
        if last_rotation != "ROTATING":
            print("EVENT: Physical rotation detected!")

    last_rotation = rotation_status

    # Display sensor readings every second
    now = time.ticks_ms()

    if time.ticks_diff(now, last_update) >= 1000:

        distance = read_distance()
        lux = read_light()

        print(
            "Distance:", distance, "mm",
            "| Light:", round(lux, 2), "lux",
            "| Tilt:", round(tilt, 1),
            "|", tilt_status,
            "|", rotation_status,
            "| Rudder:", rudder_status,
            "| Headlight:", headlight_status
        )

        last_update = now

    time.sleep_ms(20)
 