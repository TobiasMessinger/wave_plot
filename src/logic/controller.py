import numpy as np
from typing import Dict, Type
from ..waveforms.base import WaveformBase
from ..waveforms.sine import SineWave
from ..waveforms.square import SquareWave
from ..waveforms.triangle import TriangleWave
from ..waveforms.sawtooth import SawtoothWave


class WaveformController:
    def __init__(self):
        self.waveform_types: Dict[str, Type[WaveformBase]] = {
            "Sine": SineWave,
            "Square": SquareWave,
            "Triangle": TriangleWave,
            "Sawtooth": SawtoothWave
        }

        self.current_waveform = SineWave(frequency=1000.0, amplitude=1.0)
        self.sample_rate = 100000.0

    def set_waveform_type(self, waveform_name: str):
        if waveform_name in self.waveform_types:
            current_freq = self.current_waveform.frequency
            current_amp = self.current_waveform.amplitude

            waveform_class = self.waveform_types[waveform_name]
            self.current_waveform = waveform_class(frequency=current_freq, amplitude=current_amp)

    def set_frequency(self, frequency: float):
        try:
            self.current_waveform.frequency = frequency
        except ValueError as e:
            print(f"Invalid frequency: {e}")

    def set_amplitude(self, amplitude: float):
        try:
            self.current_waveform.amplitude = amplitude
        except ValueError as e:
            print(f"Invalid amplitude: {e}")

    def generate_display_data(self, time_base: float, num_points: int = 1000) -> np.ndarray:
        duration = time_base * 10

        if duration <= 0:
            return np.zeros(num_points)

        required_sample_rate = max(self.sample_rate, num_points / duration)

        try:
            data = self.current_waveform.generate_samples(required_sample_rate, duration)

            if len(data) != num_points:
                indices = np.linspace(0, len(data) - 1, num_points, dtype=int)
                data = data[indices]

            return data

        except Exception as e:
            print(f"Error generating waveform data: {e}")
            return np.zeros(num_points)

    def get_current_waveform_info(self) -> Dict[str, any]:
        return {
            "type": type(self.current_waveform).__name__,
            "frequency": self.current_waveform.frequency,
            "amplitude": self.current_waveform.amplitude
        }