import numpy as np
from .base import WaveformBase


class TriangleWave(WaveformBase):
    def generate_samples(self, sample_rate: float, duration: float) -> np.ndarray:
        num_samples = int(sample_rate * duration)
        t = np.linspace(0, duration, num_samples, endpoint=False)
        phase = (self.frequency * t) % 1.0
        triangle = np.where(phase < 0.5, 4 * phase - 1, 3 - 4 * phase)
        return self.amplitude * triangle

    def get_value_at_time(self, t: float) -> float:
        phase = (self.frequency * t) % 1.0
        if phase < 0.5:
            triangle = 4 * phase - 1
        else:
            triangle = 3 - 4 * phase
        return self.amplitude * triangle