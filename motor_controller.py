import time
import serial


class MotorController:
    """Serial interface for the ESP32 bench prototype."""

    def __init__(self, port="/dev/ttyACM0", baudrate=115200, timeout=1):
        self.ser = serial.Serial(port, baudrate, timeout=timeout)
        time.sleep(2)

    def send(self, command):
        if command not in {"OPEN", "CLOSE", "NEUTRAL"}:
            raise ValueError("Unsupported command.")
        self.ser.write((command + "\n").encode("ascii"))
        return self.ser.readline().decode("utf-8", errors="replace").strip()

    def open_hand(self):
        return self.send("OPEN")

    def close_hand(self):
        return self.send("CLOSE")

    def neutral(self):
        return self.send("NEUTRAL")

    def disconnect(self):
        if self.ser and self.ser.is_open:
            self.ser.close()
