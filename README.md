# Dataset

Store only data you have permission and consent to use. EEG is sensitive
biometric information. Do not publish identifiable raw recordings.

For model training, prepare:
- `X`: trials × channels × samples
- `y`: one class label per trial
- optional `groups`: recording-session or participant identifier for grouped CV

Document electrode montage, reference, sampling rate, filters, event timing,
participant/session protocol, exclusions and preprocessing. Never label
synthetic or simulated signals as real EEG.
