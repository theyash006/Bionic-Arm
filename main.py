"""
NEUROARM X integration placeholder.

The acquisition function is deliberately not implemented. Do not connect this
program to actuators until the acquisition pipeline, classifier, command
validation and independent hardware safety system have been tested separately.
"""
def main():
    raise SystemExit(
        "End-to-end integration is pending. Implement and validate a hardware-"
        "specific EEG acquisition source before enabling actuator commands."
    )


if __name__ == "__main__":
    main()
