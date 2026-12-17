# NEUROARM X
### Experimental EEG-Based Brain–Computer Interface (BCI) Robotic Arm

**NEUROARM X** is an experimental Brain–Computer Interface (BCI) project focused on translating brain activity into control commands for a robotic arm.

The project explores EEG signal acquisition, digital signal processing, motor-imagery classification, machine learning, embedded systems, and robotic actuation.

The long-term objective is to develop a system in which a user can perform imagined hand movements to generate commands for a robotic arm.

> **Development Status: Work in Progress (WIP)**  
> This repository contains early software prototypes, hardware development plans, and system architecture. It does not yet demonstrate a validated, end-to-end EEG-controlled robotic arm.

---

# 1. Project Objectives

The primary objectives of NEUROARM X are:

- Develop an EEG acquisition system capable of recording neural signals.
- Interface an appropriate EEG analog front end with a high-resolution ADC.
- Process raw EEG signals using digital signal-processing techniques.
- Investigate motor-imagery classification using machine-learning algorithms.
- Map classified brain activity to robotic movement commands.
- Develop an ESP32-based embedded motor-control system.
- Integrate the software, electronics, and mechanical components into a robotic arm.
- Investigate the possibilities of non-invasive brain–computer interaction.

---

# 2. Proposed System Architecture

The proposed system follows this architecture:

```text
       EEG ELECTRODES
             |
             v
    EEG ANALOG FRONT END
  (Amplification and Protection)
             |
             v
       ADS1260 ADC
             |
             v
      RASPBERRY PI 5
             |
             v
     EEG SIGNAL PROCESSING
             |
             v
    FEATURE EXTRACTION
             |
             v
    CSP + LDA CLASSIFIER
             |
             v
     COMMAND VALIDATION
             |
             v
        ESP32-C6
             |
             v
      MOTOR CONTROLLER
             |
             v
       SERVO MOTORS
             |
             v
        ROBOTIC ARM
```

### Proposed Brain-to-Movement Mapping

| Imagined Activity | Proposed Command | Robotic Action |
|---|---|---|
| Left-hand motor imagery | OPEN | Open the robotic hand |
| Right-hand motor imagery | CLOSE | Close the robotic hand |
| Rest / no confident prediction | NEUTRAL | Maintain a safe neutral state |

These mappings are experimental. Actual classification performance must be established using properly recorded and labelled EEG data.

---

# 3. Hardware Components

The following components form the proposed hardware platform.

| Component | Purpose | Development Status |
|---|---|---|
| Raspberry Pi 5 | Main processing unit for EEG processing and classification | Selected |
| ADS1260 | High-resolution analog-to-digital conversion | Under verification |
| EEG Electrodes | Recording electrical brain activity | Selection / integration pending |
| EEG Analog Front End | Signal conditioning, amplification and input protection | Required |
| ESP32-C6 | Embedded robotic control and communication | Selected |
| Servo Motors | Robotic joint and hand movement | Model and configuration pending |
| Motor Power Supply | Dedicated power for actuators | To be finalized |
| Robotic Arm Frame | Mechanical structure and joint assembly | Development pending |
| Connecting Wires | Electrical interconnections | Required |
| USB / Serial Interface | Communication and debugging | Planned |

### Important Hardware Considerations

**Raspberry Pi 5**

Acts as the main processing platform. It is responsible for signal processing, feature extraction, classifier execution, and communication with the embedded controller.

**ADS1260**

A precision ADC intended for analog signal conversion. It is not a complete EEG acquisition system or an EEG analog front end.

A suitable high-input-impedance, low-noise, protected and electrically isolated EEG front end is required before connecting electrodes.

**ESP32-C6**

Handles embedded control tasks and receives validated movement commands from the Raspberry Pi.

**Servo Motors**

Provide mechanical movement for the robotic arm. Their torque, operating voltage, current requirements, range of motion, and mechanical compatibility must be verified before installation.

**Power System**

The Raspberry Pi and servo motors should use appropriately regulated power supplies. Servo current must not be drawn directly from the Raspberry Pi's GPIO supply.

---

# 4. Technologies and Tools Used

## Programming Languages

| Technology | Application |
|---|---|
| Python | Main application and EEG processing |
| C++ | ESP32 embedded firmware |
| Arduino Framework | Microcontroller development |

## Python Libraries and Frameworks

| Library | Purpose |
|---|---|
| NumPy | Numerical computation and EEG array processing |
| SciPy | Digital signal filtering and signal analysis |
| MNE-Python | EEG data handling and analysis |
| Scikit-learn | Machine-learning model development |
| PySerial | Raspberry Pi to ESP32 serial communication |
| Joblib | Saving and loading trained machine-learning models |
| Matplotlib | EEG signal visualization and plotting |

## Signal Processing Techniques

The project investigates the following techniques:

- Band-pass filtering
- Notch filtering
- Noise reduction
- Frequency-domain analysis
- Power Spectral Density (PSD)
- EEG feature extraction
- Signal normalization

## Machine Learning

The initial classification approach uses:

**Common Spatial Patterns (CSP)**

CSP is a feature-extraction technique used to identify spatial patterns that distinguish different EEG classes.

**Linear Discriminant Analysis (LDA)**

LDA is a supervised machine-learning algorithm used to classify extracted features into different categories.

### Initial Classification Pipeline

```text
Raw EEG Data
     |
     v
Signal Filtering
     |
     v
Epoch Segmentation
     |
     v
CSP Feature Extraction
     |
     v
LDA Classification
     |
     v
Predicted Class
     |
     v
Movement Command
```

CSP and LDA are the initial baseline methods. Other classification approaches may be investigated in future development.

## Embedded Technologies

- ESP32-C6
- Arduino Framework
- Serial Communication
- PWM-Based Servo Control
- Embedded C++
- Hardware Watchdog Concepts

## Development Environment

- Raspberry Pi OS
- Linux
- Python 3
- Visual Studio Code
- Arduino IDE
- Git
- GitHub

---

# 5. Software Architecture

The software is divided into independent modules to make development, testing, and future integration easier.

### EEG Acquisition Module

Responsible for communication with the ADC and collecting digitized EEG samples.

### Signal Processing Module

Responsible for filtering signals, removing unwanted frequency components, and preparing data for analysis.

### Feature Extraction Module

Extracts useful information from processed EEG signals.

### Machine Learning Module

Trains and evaluates the motor-imagery classification model.

### Motor Controller Module

Handles communication between the Raspberry Pi and ESP32-C6.

### Embedded Control Module

Receives commands and controls the robotic actuators.

### Visualization Module

Planned for displaying EEG signals, classifier predictions, and system status.

---

# 6. Repository Structure

```text
NEUROARM-X/
│
├── acquisition/
│   ├── __init__.py
│   └── ads1260.py
│
├── processing/
│   ├── __init__.py
│   ├── filters.py
│   └── features.py
│
├── models/
│   ├── __init__.py
│   ├── train_bci.py
│   └── predict.py
│
├── embedded/
│   └── esp32_bionic_arm.ino
│
├── visualization/
│   └── README.md
│
├── dataset/
│   └── README.md
│
├── docs/
│   └── SAFETY.md
│
├── results/
│   └── RESULTS.md
│
├── main.py
├── motor_controller.py
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

---

# 7. Current Development Status

| Subsystem | Status |
|---|---|
| Project architecture | Documented |
| Hardware selection | Initial selection completed |
| Raspberry Pi 5 setup | Planned platform |
| ADS1260 interface | Preliminary software scaffold |
| EEG analog front end | Design and verification pending |
| EEG signal acquisition | Not validated |
| Signal filtering | Initial implementation |
| Feature extraction | Initial implementation |
| CSP feature extraction | Prototype |
| LDA classification | Prototype |
| Dataset preparation | Pending real labelled EEG data |
| ESP32-C6 firmware | Bench prototype |
| Servo control | Requires hardware verification |
| Robotic arm assembly | In development |
| End-to-end integration | Not implemented |
| Experimental evaluation | Pending |

---

# 8. Installation and Setup

### Requirements

- Python 3
- Raspberry Pi OS or compatible Linux environment
- Git
- Python package dependencies

### Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/NEUROARM-X.git
```

```bash
cd NEUROARM-X
```

### Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

On Windows:

```bash
.venv\Scripts\activate
```

The ADS1260 acquisition driver is intentionally incomplete until the exact hardware schematic, electrical requirements, and datasheet communication sequence have been verified.

---

# 9. EEG Dataset and Model Training

The initial machine-learning pipeline is designed to work with labelled EEG recordings.

Expected dataset format:

| Variable | Description |
|---|---|
| X | EEG signal samples |
| y | Corresponding class labels |
| Trials | Number of recorded EEG trials |
| Channels | Number of EEG channels |
| Samples | Number of samples per trial |

Expected NumPy shapes:

```python
X.shape = (trials, channels, samples)
y.shape = (trials,)
```

### Proposed Model Training Process

1. Collect consented and correctly labelled EEG recordings.
2. Inspect signal quality.
3. Apply appropriate filtering.
4. Segment recordings into trials or epochs.
5. Extract CSP features.
6. Train an LDA classifier.
7. Evaluate classification performance.
8. Save the trained model.
9. Test predictions using separate recordings.

Evaluation should use appropriate session-wise or participant-wise splits to reduce data leakage.

No simulated or fabricated EEG data should be presented as real experimental recordings.

---

# 10. Communication Between Raspberry Pi and ESP32

The proposed communication architecture uses serial communication.

```text
Raspberry Pi 5
      |
      | USB / UART Serial
      |
      v
   ESP32-C6
      |
      v
Command Validation
      |
      v
Servo Control
```

Example proposed commands:

| Command | Description |
|---|---|
| OPEN | Open the robotic hand |
| CLOSE | Close the robotic hand |
| NEUTRAL | Return to a defined safe state |

Future communication improvements may include:

- Command validation
- Communication timeouts
- Watchdog monitoring
- Error handling
- Command acknowledgements
- Emergency power cutoff integration

---

# 11. Testing and Experimental Evaluation

Each subsystem should be tested independently before full integration.

### Hardware Testing

- Verify power supply voltage and current capacity.
- Verify ADC electrical connections.
- Confirm SPI communication.
- Validate ADC readings using safe test signals.
- Verify servo operation without mechanical load.

### Signal Processing Testing

- Inspect raw and filtered signals.
- Verify sampling frequency.
- Evaluate filtering performance.
- Check signal quality and noise levels.

### Machine Learning Testing

- Evaluate classification accuracy.
- Calculate precision, recall, and F1-score.
- Inspect the confusion matrix.
- Test on recordings not used during training.

### Robotic Control Testing

- Verify serial communication.
- Check command handling.
- Test actuator movement independently.
- Verify travel limits and emergency power cutoff.

### Performance Metrics

The following metrics may be reported once actual experiments are completed:

| Metric | Description |
|---|---|
| Classification Accuracy | Percentage of correctly classified trials |
| Precision | Reliability of positive predictions |
| Recall | Ability to identify the correct class |
| F1-Score | Balance between precision and recall |
| Response Latency | Time between input processing and command generation |
| Sampling Rate | Number of EEG samples acquired per second |
| System Reliability | Consistency during repeated testing |

No performance figures are claimed until measured and documented.

---

# 12. Safety Considerations

NEUROARM X is an educational research prototype. It is not a medical device or clinically validated prosthetic system.

**EEG Electrical Safety**

- Never connect electrodes directly to the ADS1260.
- Do not connect a person to an unverified electrode or ADC circuit.
- Human-connected acquisition requires a properly designed, battery-powered, electrically isolated and protected EEG front end.
- Have the electrical design reviewed by a qualified engineer.
- Do not use a mains-connected or non-isolated experimental circuit for human-connected measurements.

**Robotic Safety**

- Test motors with the robotic arm secured and unloaded.
- Use an independent hardware emergency power cutoff.
- Implement mechanical travel limits.
- Use suitable current limiting.
- Implement watchdog and communication-failure handling.
- Do not attach the prototype to a person during initial testing.

A software STOP or NEUTRAL command is not a substitute for an independent physical emergency stop.

---

# 13. Future Development Roadmap

### Phase 1 — Hardware Development
- Finalize the EEG analog front-end design.
- Verify the ADS1260 hardware.
- Validate SPI communication.
- Establish safe power architecture.

### Phase 2 — EEG Signal Acquisition
- Validate the acquisition pipeline using safe electrical test signals.
- Verify sampling frequency and signal scaling.
- Establish signal-quality checks.
- Develop EEG recording and visualization tools.

### Phase 3 — Signal Processing and AI
- Implement EEG preprocessing.
- Develop labelled motor-imagery datasets.
- Train CSP + LDA models.
- Evaluate classification performance.
- Investigate alternative classification algorithms.

### Phase 4 — Embedded Robotics
- Develop ESP32-C6 firmware.
- Implement reliable serial communication.
- Integrate servo motors.
- Develop mechanical movement limits and safety mechanisms.

### Phase 5 — System Integration
- Connect the EEG processing pipeline to the embedded controller.
- Implement command validation.
- Measure end-to-end response latency.
- Conduct controlled and documented system tests.

### Phase 6 — Research and Optimization
- Improve classification reliability.
- Optimize processing latency.
- Investigate additional motor-imagery classes.
- Explore more advanced BCI algorithms.
- Improve robotic movement precision.

---

# 14. Research Direction

NEUROARM X explores the intersection of:

- Brain–Computer Interfaces
- Biomedical Signal Processing
- Artificial Intelligence
- Machine Learning
- Embedded Systems
- Robotics and Automation
- Human–Machine Interaction
- Assistive Technology

The long-term research direction is to investigate how non-invasive neural-signal processing can be used to develop accessible and intelligent robotic control systems.

---

# 15. Results and Documentation

Experimental results will be maintained separately to ensure that reported performance is supported by actual measurements.

See:

- `results/RESULTS.md` — Experimental results and performance records.
- `docs/SAFETY.md` — Hardware and testing safety considerations.
- `dataset/README.md` — Dataset preparation and organization.

---

# 16. Contributing

Contributions, technical suggestions, bug reports, and research discussions are welcome.

Before contributing:

1. Review the project architecture.
2. Understand the hardware and electrical safety requirements.
3. Test changes independently.
4. Document experimental results.
5. Avoid reporting unverified functionality as completed.

---

# 17. License

This project is distributed under the MIT License.

See the `LICENSE` file for details.

---

# NEUROARM X

**Connecting Neural Signals with Intelligent Robotics.**

*An experimental journey into Brain–Computer Interfaces, Artificial Intelligence, and Robotic Control.*

**Project Status:** Work in Progress  
**Primary Platform:** Raspberry Pi 5 + ESP32-C6  
**Initial ML Approach:** CSP + LDA  
**Primary Application:** Experimental EEG-Based Robotic Arm Control
