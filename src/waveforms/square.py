import numpy as np
from .base import WaveformBase


class SquareWave(WaveformBase):
    def generate_samples(self, sample_rate: float, duration: float) -> np.ndarray:
        num_samples = int(sample_rate * duration)
        t = np.linspace(0, duration, num_samples, endpoint=False)
        return self.amplitude * np.sign(np.sin(2 * np.pi * self.frequency * t))

    def get_value_at_time(self, t: float) -> float:
        return self.amplitude * np.sign(np.sin(2 * np.pi * self.frequency * t))