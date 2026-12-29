# Move the camera gimbal with the keyboard.
# A/D pan, W/S tilt, H home, F toggle flag, Q quit.

import numpy as np
import cv2
import config as cfg
import servo_link

# Where the gimbal is pointing right now
pan_angle = cfg.PAN_HOME # stating current pan angle as 0
tilt_angle = cfg.TILT_HOME # stating current tilt angle as 87
flag_up = False


def clamp(angle, low, high):
    """Keep an angle between its safe limits."""
    # min keeps the smaller number, so the angle can't go above the high limit.
    # max keeps the bigger number, so the angle can't go below the low limit.
    #Inverse of Intuitive thought
    return max(low, min(high, angle))

def pan_to_raw(angle):
    """The servo's centre is 90, so 0 (straight ahead) becomes 90."""
    return angle + 90


def send_current_state():
    # Always sends all three values, even if only one changed.
    # Tilt is already in servo degrees, so only pan gets converted.
    servo_link.send_raw(pan_to_raw(pan_angle), tilt_angle, flag_up)


def set_pan_angle(angle):
    global pan_angle  # change the one at the top of the file, not a local copy
    pan_angle = clamp(angle, cfg.PAN_MIN, cfg.PAN_MAX)
    send_current_state()


def set_tilt_angle(angle):
    global tilt_angle
    tilt_angle = clamp(angle, cfg.TILT_MIN, cfg.TILT_MAX)
    send_current_state()


def set_flag(up):
    global flag_up
    flag_up = up
    send_current_state()


def go_home():
    global pan_angle, tilt_angle, flag_up
    pan_angle = cfg.PAN_HOME
    tilt_angle = cfg.TILT_HOME
    flag_up = False
    send_current_state()


def draw_status(frame):
    """Write the current angles in the window."""
    lines = [
        f"pan:  {pan_angle:+.1f} deg   (limits {cfg.PAN_MIN} to {cfg.PAN_MAX})",
        f"tilt: {tilt_angle:.1f} deg    (limits {cfg.TILT_MIN} to {cfg.TILT_MAX})",
        f"flag: {'UP' if flag_up else 'down'}",
        "",
        "A/D pan   W/S tilt   H home   F flag   Q quit",
    ]
    for i, line in enumerate(lines):
        cv2.putText(frame, line, (10, 30 + i * 28), cv2.FONT_HERSHEY_SIMPLEX,
                    0.6, (255, 255, 255), 2)


def run_keyboard_control():
    window = "gimbal control - press Q to quit"
    cv2.namedWindow(window)

    while True:
        # A fresh black picture each time, so old text doesn't stay on it
        frame = np.zeros((190, 640, 3), dtype="uint8")
        draw_status(frame)
        cv2.imshow(window, frame)

        # Wait up to 30 ms for a key, then keep going so the window stays alive.
        # waitKey gives a number, and ord() turns a letter into its number.
        key = cv2.waitKey(30) & 0xFF

        if key == ord("q"):
            break
        elif key == ord("a"):
            # On this frame, a bigger pan angle turns LEFT
            set_pan_angle(pan_angle + cfg.STEP_DEGREES)
        elif key == ord("d"):
            set_pan_angle(pan_angle - cfg.STEP_DEGREES)
        elif key == ord("w"):
            set_tilt_angle(tilt_angle + cfg.STEP_DEGREES)
        elif key == ord("s"):
            set_tilt_angle(tilt_angle - cfg.STEP_DEGREES)
        elif key == ord("h"):
            go_home()
        elif key == ord("f"):
            set_flag(not flag_up)


def main():
    print("Connecting to the ESP32...")
    if not servo_link.connect(cfg.SERIAL_PORT, cfg.BAUD_RATE):
        print("Not connected. The keys will work, but nothing will move.")

    # Never move until someone has checked the gimbal
    answer = input("Is the gimbal clear and safe to move? [y/n] ")
    if answer.strip().lower() != "y":
        print("Okay, not moving.")
        servo_link.close()
        return

    try:
        run_keyboard_control()
    finally:
        # Runs no matter how the program ends
        set_flag(False)
        cv2.destroyAllWindows()
        servo_link.close()
        print("Done.")


if __name__ == "__main__":
    main()
