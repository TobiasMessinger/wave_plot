# Waveform Display - Oscilloscope Simulator

A Python application that displays waveforms using pygame, designed to simulate an oscilloscope interface.

## Features

- **Oscilloscope Display**: Real-time waveform visualization with adjustable time base and amplitude scaling
- **Waveform Types**: Sine, square, triangle, and sawtooth waves
- **Frequency Control**: Adjustable from 1 Hz to 1 MHz
- **Amplitude Control**: Adjustable from 0.0V to 10.0V in 0.1V steps
- **Interactive Controls**: Mouse wheel scrolling for time base and amplitude adjustment
- **Extensible Design**: Easy to add new waveform types through virtual base class

## Requirements

- Python 3.13
- pygame 2.6.1
- numpy 2.3.3

## Installation

1. Clone or download this repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
3. Activate the virtual environment:
   ```bash
   venv/Scripts/activate  # Windows
   source venv/bin/activate  # Linux/Mac
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the application:
```bash
python src/main.py
```

### Controls

- **Left Panel (Oscilloscope)**:
  - Mouse wheel: Adjust time base (hold Shift to adjust amplitude scale)
  - Display shows current time base and amplitude scale settings

- **Right Panel (Controls)**:
  - Dropdown: Select waveform type (Sine, Square, Triangle, Sawtooth)
  - Frequency slider: Adjust frequency from 1 Hz to 1 MHz
  - Amplitude slider: Adjust amplitude from 0.0V to 10.0V

### Keyboard Shortcuts

- **ESC**: Exit application
- **Shift + Mouse Wheel**: Adjust amplitude scale instead of time base

## Project Structure

```
wave_plot/
├── src/
│   ├── gui/
│   │   ├── main_window.py    # Main application window
│   │   ├── oscilloscope.py   # Oscilloscope display component
│   │   └── controls.py       # Control panel with sliders and dropdown
│   ├── waveforms/
│   │   ├── base.py          # Abstract base class for waveforms
│   │   ├── sine.py          # Sine wave implementation
│   │   ├── square.py        # Square wave implementation
│   │   ├── triangle.py      # Triangle wave implementation
│   │   └── sawtooth.py      # Sawtooth wave implementation
│   ├── logic/
│   │   └── controller.py    # Waveform generation and control logic
│   └── main.py              # Application entry point
├── venv/                    # Virtual environment
├── requirements.txt         # Python dependencies
├── .gitignore              # Git ignore file
└── README.md               # This file
```

## Adding New Waveform Types

To add a new waveform type:

1. Create a new file in `src/waveforms/` (e.g., `custom_wave.py`)
2. Inherit from `WaveformBase` and implement the required methods:
   ```python
   from .base import WaveformBase
   import numpy as np

   class CustomWave(WaveformBase):
       def generate_samples(self, sample_rate: float, duration: float) -> np.ndarray:
           # Implement your waveform generation logic
           pass

       def get_value_at_time(self, t: float) -> float:
           # Implement single point calculation
           pass
   ```
3. Add your waveform to the controller in `src/logic/controller.py`:
   ```python
   from ..waveforms.custom_wave import CustomWave

   self.waveform_types["Custom"] = CustomWave
   ```
4. Update the dropdown options in `src/gui/controls.py` if needed

## License

This project is open source and available under the MIT License.