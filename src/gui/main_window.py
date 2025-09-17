import pygame
import sys
from .oscilloscope import OscilloscopeDisplay
from .controls import ControlPanel


class MainWindow:
    def __init__(self, width: int = 1200, height: int = 800):
        pygame.init()
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Waveform Display - Oscilloscope")

        self.background_color = (30, 30, 30)
        self.running = True
        self.clock = pygame.time.Clock()

        scope_width = int(width * 0.7)
        scope_height = height - 40
        controls_width = width - scope_width - 30

        self.oscilloscope = OscilloscopeDisplay(20, 20, scope_width, scope_height)
        self.control_panel = ControlPanel(scope_width + 30, 20, controls_width, scope_height)

        self.oscilloscope.initialize_font()
        self.control_panel.initialize_fonts()

        self.waveform_changed_callback = None
        self.frequency_changed_callback = None
        self.amplitude_changed_callback = None

    def set_waveform_changed_callback(self, callback):
        self.waveform_changed_callback = callback
        self.control_panel.set_waveform_callback(self._on_waveform_changed)

    def set_frequency_changed_callback(self, callback):
        self.frequency_changed_callback = callback
        self.control_panel.set_frequency_callback(self._on_frequency_changed)

    def set_amplitude_changed_callback(self, callback):
        self.amplitude_changed_callback = callback
        self.control_panel.set_amplitude_callback(self._on_amplitude_changed)

    def _on_waveform_changed(self, index: int, name: str):
        if self.waveform_changed_callback:
            self.waveform_changed_callback(index, name)

    def _on_frequency_changed(self, frequency: float):
        if self.frequency_changed_callback:
            self.frequency_changed_callback(frequency)

    def _on_amplitude_changed(self, amplitude: float):
        if self.amplitude_changed_callback:
            self.amplitude_changed_callback(amplitude)

    def update_waveform_data(self, data):
        self.oscilloscope.update_data(data)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                return

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                    return

            if event.type == pygame.MOUSEWHEEL:
                mouse_pos = pygame.mouse.get_pos()
                self.oscilloscope.handle_mouse_wheel(event, mouse_pos)

            self.control_panel.handle_event(event)

    def draw(self):
        self.screen.fill(self.background_color)
        self.oscilloscope.draw(self.screen)
        self.control_panel.draw(self.screen)
        pygame.display.flip()

    def run(self):
        while self.running:
            self.handle_events()
            self.draw()
            self.clock.tick(60)

        pygame.quit()

    def is_running(self):
        return self.running

    def get_time_base(self):
        return self.oscilloscope.time_base