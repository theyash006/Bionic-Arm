from pathlib import Path
import joblib
import numpy as np


class BCIController:
    def __init__(self, model_path="models/bci_model.joblib",
                 confidence_threshold=0.75):
        path = Path(model_path)
        if not path.exists():
            raise FileNotFoundError(
                f"Trained model not found: {path}. Train and validate first."
            )
        self.model = joblib.load(path)
        self.confidence_threshold = float(confidence_threshold)

    def predict(self, eeg_window):
        eeg_window = np.asarray(eeg_window, dtype=float)
        if eeg_window.ndim != 2:
            raise ValueError("Expected (channels, samples) EEG window.")

        probabilities = self.model.predict_proba(eeg_window[np.newaxis, ...])[0]
        index = int(np.argmax(probabilities))
        confidence = float(probabilities[index])
        label = self.model.classes_[index]

        if confidence < self.confidence_threshold:
            return {"label": None, "confidence": confidence,
                    "probabilities": probabilities}

        return {"label": label, "confidence": confidence,
                "probabilities": probabilities}
