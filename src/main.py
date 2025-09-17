#!/usr/bin/env python3

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.gui.main_window import MainWindow
from src.logic.controller import WaveformController


class WaveformDisplayApp:
    def __init__(self):
        self.controller = WaveformController()
        self.window = MainWindow()

        self.window.set_waveform_changed_callback(self.on_waveform_changed)
        self.window.set_frequency_changed_callback(self.on_frequency_changed)
        self.window.set_amplitude_changed_callback(self.on_amplitude_changed)

        self.update_display()

    def on_waveform_changed(self, index: int, name: str):
        self.controller.set_waveform_type(name)
        self.update_display()

    def on_frequency_changed(self, frequency: float):
        self.controller.set_frequency(frequency)
        self.update_display()

    def on_amplitude_changed(self, amplitude: float):
        self.controller.set_amplitude(amplitude)
        self.update_display()

    def update_display(self):
        time_base = self.window.get_time_base()
        waveform_data = self.controller.generate_display_data(time_base)
        self.window.update_waveform_data(waveform_data)

    def run(self):
        while self.window.is_running():
            self.window.handle_events()
            self.update_display()
            self.window.draw()

        self.window.run()


def main():
    try:
        app = WaveformDisplayApp()
        app.run()
    except KeyboardInterrupt:
        print("\nExiting...")
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()