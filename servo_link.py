# Talks to the ESP32 over USB.

import time
import serial

_connection = None


def connect(port, baud_rate):
    """Open the USB connection. Returns False if the ESP32 isn't there."""
    global _connection
    try:
        _connection = serial.Serial(port, baud_rate, timeout=1)
        time.sleep(2)  # the ESP32 restarts when the port opens
        return True
    except serial.SerialException as e:
        print(f"could not connect to {port}: {e}")
        _connection = None
        return False


def send_raw(pan_angle, tilt_angle, flag_up):
    """Send one line of text to the ESP32, like "90.0,87.0,0"."""
    if _connection is None:
        return

    # :.1f keeps one decimal place. \n tells the ESP32 the message is finished.
    command = f"{pan_angle:.1f},{tilt_angle:.1f},{1 if flag_up else 0}\n"
    try:
        # USB sends bytes, so encode() turns the text into bytes
        _connection.write(command.encode("utf-8"))
    except serial.SerialException as e:
        print(f"lost connection to the ESP32: {e}")


def close():
    if _connection is not None:
        _connection.close()
