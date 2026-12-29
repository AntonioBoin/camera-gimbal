# 2-Axis Camera Gimbal

A pan/tilt camera gimbal I'm building from scratch. This is the code for moving it by hand with a keyboard.

![The gimbal: welded steel frame, servos, and ESP32 wiring](images/gimbal.jpg)

I designed, fabricated, and MIG-welded the frame, and wired an ESP32 to the servo motors. The control software was written with the help of Claude Code.

More photos and a video: [antonioboin.dev/projects](https://www.antonioboin.dev/projects#gimbal)

## How it works

1. You press a key on the computer.
2. `gimbal_control.py` works out the new angle and keeps it inside the safe limits.
3. `servo_link.py` sends one line of text over USB, like `90.0,87.0,0` (pan, tilt, flag).
4. The ESP32 reads that line and moves the servos.

## Controls

| Key | What it does |
|---|---|
| A / D | Pan left / right |
| W / S | Tilt |
| H | Go back to the home position |
| F | Raise or lower a small flag servo |
| Q | Quit |

## Parts

- ESP32 dev board
- 2 DS3218 20 kg servos (pan and tilt)
- 1 SG90 servo (flag)
- 6 V power supply for the servos

| Servo | ESP32 pin |
|---|---|
| Pan | 5 |
| Tilt | 4 |
| Flag | 33 |

## Running it

1. Open `esp32_firmware/esp32_firmware.ino` in the Arduino IDE, install the **ESP32Servo** library, and upload it to the ESP32.
2. Install the Python packages: `pip install -r requirements.txt`
3. Set `SERIAL_PORT` in `config.py` to your ESP32's port.
4. Close the Arduino Serial Monitor, since only one program can use the port at a time.
5. Run `python gimbal_control.py`

The limits in `config.py` are for my frame. Find your own before moving it far.

## What's next

Colour detection and automatic movement work, but reliable target tracking is still in progress, so that code isn't here yet.
