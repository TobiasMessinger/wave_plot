from abc import ABC, abstractmethod
import numpy as np


class WaveformBase(ABC):
    def __init__(self, frequency: float = 1000.0, amplitude: float = 1.0):
        self._frequency = frequency
        self._amplitude = amplitude

    @property
    def frequency(self) -> float:
        return self._frequency

    @frequency.setter
    def frequency(self, value: float) -> None:
        if not (1.0 <= value <= 1e6):
            raise ValueError("Frequency must be between 1 Hz and 1 MHz")
        self._frequency = value

    @property
    def amplitude(self) -> float:
        return self._amplitude

    @amplitude.setter
    def amplitude(self, value: float) -> None:
        if not (0.0 <= value <= 10.0):
            raise ValueError("Amplitude must be between 0.0 and 10.0")
        self._amplitude = value

    @abstractmethod
    def generate_samples(self, sample_rate: float, duration: float) -> np.ndarray:
        pass

    @abstractmethod
    def get_value_at_time(self, t: float) -> float:
        pass