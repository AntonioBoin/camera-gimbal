// Runs on the ESP32. Reads angles sent over USB and moves the servos.
// The laptop decides the angles. This code just reads them, checks them, and moves.

#include <ESP32Servo.h>

// One Servo object for each motor
Servo panServo;
Servo tiltServo;
Servo flagServo;

// Which ESP32 pin each servo's signal wire goes to
const int PAN_PIN = 5;
const int TILT_PIN = 4;
const int FLAG_PIN = 33;

// The flag servo only has two positions
const int FLAG_DOWN_ANGLE = 0;
const int FLAG_UP_ANGLE = 80;

// Safe ranges for this frame, in raw servo degrees. Must match config.py.
// Pan is -30 to 30 in config.py, which is 60 to 120 here (add 90).
const int PAN_MIN = 60;
const int PAN_MAX = 120;
const int TILT_MIN = 72;
const int TILT_MAX = 99;

// The message so far. It arrives one character at a time.
String inputLine = "";

// Runs once, when the ESP32 turns on
void setup() {
  Serial.begin(115200);  // must match BAUD_RATE in config.py
  panServo.attach(PAN_PIN);
  tiltServo.attach(TILT_PIN);
  flagServo.attach(FLAG_PIN);
  flagServo.write(FLAG_DOWN_ANGLE);  // start with the flag down
}

// Runs over and over, forever.
// Collect characters until the end of a line, then use the line.
void loop() {
  while (Serial.available() > 0) {  // while there are characters waiting
    char c = Serial.read();         // take one character
    if (c == '\n') {                // \n means the message is finished
      parseCommand(inputLine);
      inputLine = "";               // empty it for the next message
    } else {
      inputLine += c;               // not finished, so add it to the end
    }
  }
}

// One command per line: pan,tilt,flag   for example: 90.0,87.0,0
void parseCommand(String line) {
  // Find the two commas. indexOf() gives -1 if there isn't one.
  int firstComma = line.indexOf(',');
  int secondComma = line.indexOf(',', firstComma + 1);
  if (firstComma == -1 || secondComma == -1) {
    return;  // not a full command, so ignore it
  }

  // Cut out the text around the commas and turn it into numbers
  float panAngle = line.substring(0, firstComma).toFloat();
  float tiltAngle = line.substring(firstComma + 1, secondComma).toFloat();
  int flag = line.substring(secondComma + 1).toInt();

  // Python already checked the limits. This checks again in case a message is wrong.
  // constrain() keeps a number between a low and a high limit, like clamp() in Python.
  panServo.write(constrain((int)panAngle, PAN_MIN, PAN_MAX));
  tiltServo.write(constrain((int)tiltAngle, TILT_MIN, TILT_MAX));
  // 1 means flag up, anything else means flag down
  flagServo.write(flag == 1 ? FLAG_UP_ANGLE : FLAG_DOWN_ANGLE);
}
