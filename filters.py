from scipy.signal import butter, sosfiltfilt, iirnotch, filtfilt


class EEGFilter:
    """Offline EEG filtering helper. fs must equal the verified sample rate."""

    def __init__(self, fs):
        if fs <= 0:
            raise ValueError("Sampling frequency must be positive.")
        self.fs = float(fs)

    def bandpass(self, signal, low=1.0, high=40.0):
        if not 0 < low < high < self.fs / 2:
            raise ValueError("Require 0 < low < high < Nyquist frequency.")
        sos = butter(4, [low, high], btype="bandpass",
                     fs=self.fs, output="sos")
        return sosfiltfilt(sos, signal, axis=-1)

    def notch(self, signal, frequency=50.0, quality=30.0):
        if not 0 < frequency < self.fs / 2:
            raise ValueError("Notch frequency must be below Nyquist.")
        b, a = iirnotch(frequency, quality, self.fs)
        return filtfilt(b, a, signal, axis=-1)

    def process(self, signal, low=1.0, high=40.0, notch_hz=50.0):
        filtered = self.notch(signal, notch_hz)
        return self.bandpass(filtered, low, high)
