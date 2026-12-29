# Settings for the gimbal. Change numbers here instead of in the main code.

SERIAL_PORT = "COM3"   # the USB port the ESP32 shows up on
BAUD_RATE = 115200     # must match Serial.begin() in the ESP32 code

# Pan (left/right), in degrees. 0 is straight ahead.
# If you change these, change PAN_MIN and PAN_MAX in the ESP32 code too (add 90).
PAN_MIN = -30
PAN_MAX = 30
PAN_HOME = 0

# Tilt (up/down), in raw servo degrees. Found by testing the real frame.
# If you change these, change TILT_MIN and TILT_MAX in the ESP32 code too.
TILT_MIN = 72
TILT_MAX = 99
TILT_HOME = 87

# How far one key press moves the gimbal
STEP_DEGREES = 1
