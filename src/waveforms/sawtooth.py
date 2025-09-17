import numpy as np
from .base import WaveformBase


class SawtoothWave(WaveformBase):
    def generate_samples(self, sample_rate: float, duration: float) -> np.ndarray:
        num_samples = int(sample_rate * duration)
        t = np.linspace(0, duration, num_samples, endpoint=False)
        phase = (self.frequency * t) % 1.0
        return self.amplitude * (2 * phase - 1)

    def get_value_at_time(self, t: float) -> float:
        phase = (self.frequency * t) % 1.0
        return self.amplitude * (2 * phase - 1)