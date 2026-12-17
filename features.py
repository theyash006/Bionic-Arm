import numpy as np
from scipy.signal import welch


class EEGFeatures:
    """Band-power feature extraction for one channel/window."""

    def __init__(self, fs):
        self.fs = float(fs)

    def extract(self, signal):
        signal = np.asarray(signal, dtype=float)
        if signal.ndim != 1 or signal.size < 8:
            raise ValueError("Expected a 1-D signal with at least 8 samples.")

        frequencies, power = welch(
            signal, fs=self.fs, nperseg=min(signal.size, int(self.fs * 2))
        )

        bands = {
            "delta": (1, 4),
            "theta": (4, 8),
            "alpha": (8, 13),
            "beta": (13, 30),
            "gamma": (30, min(40, self.fs / 2))
        }

        features = {}
        for name, (low, high) in bands.items():
            mask = (frequencies >= low) & (frequencies < high)
            features[name] = float(np.trapz(power[mask], frequencies[mask])) \
                if np.count_nonzero(mask) > 1 else 0.0
        return features
