/*
  NEUROARM X - ESP32 servo bench prototype.

  SAFETY:
  - Bench-test with the arm unloaded and mechanically secured.
  - Verify board pinout and servo compatibility before wiring.
  - Use a separate regulated servo supply; do not power servos from GPIO.
  - Provide an independent hardware power cutoff and mechanical stops.
  - This serial STOP command is NOT an emergency stop.
  - Do not attach this prototype to a person.
*/
#include <ESP32Servo.h>

Servo fingers;
Servo thumb;

constexpr int FINGERS_PIN = 4;  // Verify for your exact ESP32-C6 board.
constexpr int THUMB_PIN = 5;    // Verify for your exact ESP32-C6 board.

constexpr int FINGERS_OPEN = 30;
constexpr int FINGERS_CLOSED = 100;
constexpr int THUMB_OPEN = 35;
constexpr int THUMB_CLOSED = 95;

String input;

void neutralPosition() {
  fingers.write(90);
  thumb.write(90);
}

void setup() {
  Serial.begin(115200);
  fingers.setPeriodHertz(50);
  thumb.setPeriodHertz(50);
  fingers.attach(FINGERS_PIN, 500, 2500);
  thumb.attach(THUMB_PIN, 500, 2500);
  neutralPosition();
  Serial.println("NEUROARM_X_BENCH_CONTROLLER_READY");
}

void executeCommand(const String& command) {
  if (command == "OPEN") {
    fingers.write(FINGERS_OPEN);
    thumb.write(THUMB_OPEN);
    Serial.println("ACK OPEN");
  } else if (command == "CLOSE") {
    fingers.write(FINGERS_CLOSED);
    thumb.write(THUMB_CLOSED);
    Serial.println("ACK CLOSE");
  } else if (command == "NEUTRAL") {
    neutralPosition();
    Serial.println("ACK NEUTRAL");
  } else {
    neutralPosition();
    Serial.println("NACK UNKNOWN_COMMAND");
  }
}

void loop() {
  while (Serial.available()) {
    char c = static_cast<char>(Serial.read());
    if (c == '\n') {
      input.trim();
      executeCommand(input);
      input = "";
    } else if (input.length() < 32) {
      input += c;
    } else {
      input = "";
      neutralPosition();
      Serial.println("NACK INPUT_TOO_LONG");
    }
  }
}
