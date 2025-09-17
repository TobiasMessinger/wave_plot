import pygame
import numpy as np
from typing import Optional


class OscilloscopeDisplay:
    def __init__(self, x: int, y: int, width: int, height: int):
        self.rect = pygame.Rect(x, y, width, height)
        self.background_color = (20, 20, 20)
        self.grid_color = (40, 40, 40)
        self.trace_color = (0, 255, 0)
        self.text_color = (200, 200, 200)

        self.time_base = 0.001
        self.amplitude_scale = 2.0
        self.grid_divisions = 10

        self.font = None
        self.data_points: Optional[np.ndarray] = None

    def initialize_font(self):
        pygame.font.init()
        self.font = pygame.font.Font(None, 24)

    def set_time_base(self, time_base: float):
        self.time_base = max(1e-6, min(1.0, time_base))

    def set_amplitude_scale(self, amplitude_scale: float):
        self.amplitude_scale = max(0.1, min(10.0, amplitude_scale))

    def update_data(self, data_points: np.ndarray):
        self.data_points = data_points

    def draw_grid(self, surface: pygame.Surface):
        for i in range(self.grid_divisions + 1):
            x = self.rect.x + i * self.rect.width // self.grid_divisions
            y = self.rect.y + i * self.rect.height // self.grid_divisions

            pygame.draw.line(surface, self.grid_color,
                           (x, self.rect.y), (x, self.rect.y + self.rect.height))
            pygame.draw.line(surface, self.grid_color,
                           (self.rect.x, y), (self.rect.x + self.rect.width, y))

    def draw_labels(self, surface: pygame.Surface):
        if not self.font:
            return

        time_label = f"Time: {self.time_base:.0e}s/div"
        amp_label = f"Amp: {self.amplitude_scale:.1f}V/div"

        time_text = self.font.render(time_label, True, self.text_color)
        amp_text = self.font.render(amp_label, True, self.text_color)

        surface.blit(time_text, (self.rect.x + 10, self.rect.y + 10))
        surface.blit(amp_text, (self.rect.x + 10, self.rect.y + 35))

    def draw_waveform(self, surface: pygame.Surface):
        if self.data_points is None or len(self.data_points) < 2:
            return

        points = []
        num_points = len(self.data_points)

        for i, amplitude in enumerate(self.data_points):
            x = self.rect.x + (i * self.rect.width) // num_points

            normalized_amp = amplitude / self.amplitude_scale
            y_offset = self.rect.height // 2
            y = self.rect.y + y_offset - int(normalized_amp * y_offset)

            y = max(self.rect.y, min(self.rect.y + self.rect.height, y))
            points.append((x, y))

        if len(points) > 1:
            pygame.draw.lines(surface, self.trace_color, False, points, 2)

    def draw(self, surface: pygame.Surface):
        pygame.draw.rect(surface, self.background_color, self.rect)
        self.draw_grid(surface)
        self.draw_waveform(surface)
        self.draw_labels(surface)
        pygame.draw.rect(surface, self.text_color, self.rect, 2)

    def handle_mouse_wheel(self, event, mouse_pos):
        if not self.rect.collidepoint(mouse_pos):
            return False

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]:
            if event.y > 0:
                self.set_amplitude_scale(self.amplitude_scale * 0.9)
            else:
                self.set_amplitude_scale(self.amplitude_scale * 1.1)
        else:
            if event.y > 0:
                self.set_time_base(self.time_base * 0.9)
            else:
                self.set_time_base(self.time_base * 1.1)
        return True