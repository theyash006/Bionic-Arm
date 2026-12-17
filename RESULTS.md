# NEUROARM X — Experimental Results

**Report status:** Pending measurements  
**Project version:** 0.1.0  
**Date:** YYYY-MM-DD  
**Hardware revision:** To be documented  
**Software commit:** To be documented

> Do not fill this file with estimated, assumed, simulated, or target values.
> Enter only results measured from the actual hardware and experiments.

## 1. Test environment
- Raspberry Pi model / OS:
- ADS1260 module and board revision:
- Analog front-end schematic / revision:
- ESP32-C6 board:
- Electrode montage (if applicable):
- Sampling rate (measured):
- ADC reference and gain:
- Test signal source:
- Firmware / software versions:

## 2. ADC verification
| Test | Method | Measured result | Pass/Fail | Evidence |
|---|---|---|---|---|
| SPI communication | | | | |
| Device/register identification | | | | |
| Register read/write | | | | |
| Data-ready timing | | | | |
| Sample rate | | | | |
| Input-referred noise | | | | |
| Voltage accuracy | | | | |
| Continuous sample integrity | | | | |

## 3. EEG acquisition (only after safety validation)
| Metric | Measured result | Method / notes |
|---|---|---|
| Number of channels | | |
| Sampling rate | | |
| Signal amplitude range | | |
| Line-noise level | | |
| Artifact rejection | | |
| Recording duration | | |

## 4. Classifier evaluation
- Dataset source and consent:
- Number of participants:
- Number of sessions:
- Trials per class:
- Class labels:
- Preprocessing:
- Validation split (participant/session-wise):
- Accuracy:
- Balanced accuracy:
- Precision / recall / F1:
- Confusion matrix:
- Limitations:

## 5. Motor-control bench tests
| Test | Number of trials | Successful trials | Failures / notes |
|---|---:|---:|---|
| OPEN command | | | |
| CLOSE command | | | |
| NEUTRAL command | | | |
| Communication-loss behavior | | | |
| Hardware power cutoff | | | |
| Mechanical travel limits | | | |

## 6. End-to-end latency
- EEG window duration:
- Processing latency:
- Classification latency:
- Communication latency:
- Actuator response latency:
- Total measured latency:
- Measurement method:

## 7. Observations and limitations
Record unexpected behavior, failures, noise sources, calibration issues and
known limitations.

## 8. Conclusion
Summarize only what the experiments demonstrate. Clearly distinguish
verified hardware behavior from planned or unverified functionality.

## 9. Evidence
Add links to plots, anonymized recordings, test logs, photographs and videos.
Do not publish identifiable EEG or other private biometric data.
