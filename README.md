# NEUROARM X

### EEG-Based Brain–Computer Interface Bionic Arm

NEUROARM X is an experimental Brain–Computer Interface (BCI) project designed to explore the integration of EEG signal acquisition, machine learning, embedded systems, and robotic prosthetics.

The project aims to translate motor imagery patterns into robotic movements using an EEG-based control architecture.

## Project Objectives

- EEG signal acquisition using ADS1260.
- Real-time neural signal processing.
- Motor imagery classification using CSP and LDA.
- Machine learning-based movement prediction.
- ESP32-based robotic actuator control.
- Multi-joint robotic arm development.

## Technology Stack

| Category | Technologies |
|---|---|
| Processing | Python, NumPy, SciPy |
| ADC | ADS1260 |
| Computing | Raspberry Pi 5 |
| Machine Learning | Scikit-learn, MNE |
| Embedded Systems | ESP32-C6 |
| Communication | Serial |
| Signal Processing | Digital Filtering, FFT |
| Robotics | Servo Motors, 3D Printing |

## System Architecture

EEG Electrodes → Analog Front End → ADS1260 → Raspberry Pi 5 → Signal Processing → CSP + LDA → ESP32-C6 → Robotic Arm

## Development Status

**Current status: Experimental / Work in Progress**

| Module | Status |
|---|---|
| System architecture | Designed |
| ADS1260 driver | Preliminary implementation |
| EEG signal processing | Initial implementation |
| CSP + LDA classifier | Implemented; validation pending |
| ESP32 motor controller | Preliminary implementation |
| Mechanical arm | In development |
| Full BCI integration | Pending |
| Real-time EEG control | Not yet validated |

## Future Development

- Multi-channel EEG acquisition.
- Improved motor imagery classification.
- Individual finger movement control.
- Real-time signal visualization.
- Wireless robotic arm communication.
- Adaptive BCI control.

## Research Direction

NEUROARM X explores the intersection of neuroscience, artificial intelligence, robotics, and human-machine interaction.

The long-term objective is to investigate accessible, intelligent BCI-controlled prosthetic systems.

## Disclaimer

This is an experimental research and educational project. It is not a certified medical device or clinically validated prosthetic system.
