# Project 2 – Underwater Rover: Sensor & Control System

## Project Overview

The purpose of this project is to design and program a sensor and control system for an underwater rover using an ESP32-S3 microcontroller and MicroPython. The system collects environmental data, detects physical movement, and allows the user to control the rover's rudder and headlight through the Thonny Shell.

## Hardware Components

- SparkFun ESP32-S3 microcontroller
- VL53L1X distance sensor
- Ambient light sensor
- IMU accelerometer and gyroscope
- Servo motor
- Onboard RGB LED
- Breadboard and jumper wires
- Qwiic connection cables

## System Features

- **Distance sensing:** Measures the distance between the sensor and nearby objects in millimeters.
- **Light sensing:** Measures ambient light intensity in lux.
- **Tilt detection:** Determines whether the rover is LEVEL or TILTED using a 30-degree threshold.
- **Rotation detection:** Displays a notification when physical rotation is detected.
- **Rudder control:** Moves the servo motor between left, center, and right positions.
- **Headlight control:** Turns the onboard RGB LED on and off.
- **Continuous monitoring:** Updates sensor readings every second while allowing the user to enter commands.
- **Command validation:** Displays a confirmation for valid commands and an error message for invalid commands.

## Pin Configuration

| Component | GPIO Pin |
|---|---|
| I2C SDA | 8 |
| I2C SCL | 9 |
| Servo motor | 7 |
| RGB LED | 46 |

## User Commands

The following commands can be entered into the Thonny Shell while the program is running.

| Command | Function |
|---|---|
| LEFT | Moves the rudder left |
| CENTER | Returns the rudder to the center |
| RIGHT | Moves the rudder right |
| ON | Turns the headlight on |
| OFF | Turns the headlight off |

Commands are not case-sensitive. Invalid commands display an error message without changing the system's controls.

## How to Run the Program

1. Connect the ESP32-S3 to the computer using a USB cable.
2. Open Thonny and select the MicroPython ESP32 interpreter.
3. Make sure the `vl53l1x.py` library is saved on the microcontroller.
4. Open the `project2.py` file.
5. Press F5 to run the program.
6. Observe the sensor readings and enter commands into the Shell.
7. Press the Stop button to end the program.

## Testing

The distance sensor was tested by moving an object closer to and farther away from the sensor. The light sensor was tested by covering and uncovering it. The IMU was tested by physically tilting and rotating the sensor. The servo motor and RGB headlight were tested using commands entered through the Thonny Shell.

The individual components were then combined into a single program and tested together.

## Known Limitations

The buzzer warning system was not implemented in the final program. Obstacle distance, tilt status, and rotation events are instead displayed through the Thonny Shell.

## Conclusion

This project demonstrates the integration of multiple sensors and output devices into a single microcontroller-based control system. The completed program provides continuous environmental monitoring, physical movement detection, and interactive control of the rover's rudder and headlight. Through this project, I gained experience with MicroPython programming, I2C communication, sensor integration, PWM control, and non-blocking user input.
