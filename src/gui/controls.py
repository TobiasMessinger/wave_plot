import pygame
from typing import Callable, List, Tuple


class Slider:
    def __init__(self, x: int, y: int, width: int, height: int,
                 min_val: float, max_val: float, initial_val: float,
                 label: str, step: float = 0.0):
        self.rect = pygame.Rect(x, y, width, height)
        self.min_val = min_val
        self.max_val = max_val
        self.value = initial_val
        self.label = label
        self.step = step
        self.dragging = False

        self.background_color = (60, 60, 60)
        self.handle_color = (150, 150, 150)
        self.active_color = (200, 200, 200)
        self.text_color = (255, 255, 255)

        self.font = None
        self.callback: Callable[[float], None] = None

    def initialize_font(self):
        pygame.font.init()
        self.font = pygame.font.Font(None, 20)

    def set_callback(self, callback: Callable[[float], None]):
        self.callback = callback

    def get_handle_pos(self) -> int:
        ratio = (self.value - self.min_val) / (self.max_val - self.min_val)
        return int(self.rect.x + ratio * self.rect.width)

    def set_value_from_pos(self, x: int):
        ratio = (x - self.rect.x) / self.rect.width
        ratio = max(0, min(1, ratio))
        new_value = self.min_val + ratio * (self.max_val - self.min_val)

        if self.step > 0:
            new_value = round(new_value / self.step) * self.step

        self.value = max(self.min_val, min(self.max_val, new_value))

        if self.callback:
            self.callback(self.value)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                self.dragging = True
                self.set_value_from_pos(event.pos[0])
                return True
        elif event.type == pygame.MOUSEBUTTONUP:
            if self.dragging:
                self.dragging = False
                return True
        elif event.type == pygame.MOUSEMOTION:
            if self.dragging:
                self.set_value_from_pos(event.pos[0])
                return True
        return False

    def draw(self, surface: pygame.Surface):
        pygame.draw.rect(surface, self.background_color, self.rect)

        handle_x = self.get_handle_pos()
        handle_color = self.active_color if self.dragging else self.handle_color
        pygame.draw.circle(surface, handle_color, (handle_x, self.rect.centery), 8)

        if self.font:
            if self.step > 0:
                value_text = f"{self.label}: {self.value:.1f}"
            elif self.max_val >= 1000:
                value_text = f"{self.label}: {self.value:.0f}"
            else:
                value_text = f"{self.label}: {self.value:.3f}"

            text_surface = self.font.render(value_text, True, self.text_color)
            text_y = self.rect.y - 25
            surface.blit(text_surface, (self.rect.x, text_y))


class Dropdown:
    def __init__(self, x: int, y: int, width: int, height: int,
                 options: List[str], initial_selection: int = 0):
        self.rect = pygame.Rect(x, y, width, height)
        self.options = options
        self.selected_index = initial_selection
        self.is_open = False

        self.background_color = (60, 60, 60)
        self.selected_color = (80, 80, 80)
        self.hover_color = (100, 100, 100)
        self.border_color = (150, 150, 150)
        self.text_color = (255, 255, 255)

        self.font = None
        self.callback: Callable[[int, str], None] = None

    def initialize_font(self):
        pygame.font.init()
        self.font = pygame.font.Font(None, 24)

    def set_callback(self, callback: Callable[[int, str], None]):
        self.callback = callback

    def get_dropdown_rect(self) -> pygame.Rect:
        dropdown_height = len(self.options) * self.rect.height
        return pygame.Rect(self.rect.x, self.rect.y + self.rect.height,
                          self.rect.width, dropdown_height)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                self.is_open = not self.is_open
                return True
            elif self.is_open:
                dropdown_rect = self.get_dropdown_rect()
                if dropdown_rect.collidepoint(event.pos):
                    option_index = (event.pos[1] - dropdown_rect.y) // self.rect.height
                    if 0 <= option_index < len(self.options):
                        self.selected_index = option_index
                        if self.callback:
                            self.callback(self.selected_index, self.options[self.selected_index])
                    self.is_open = False
                    return True
                else:
                    self.is_open = False
        return False

    def draw(self, surface: pygame.Surface):
        pygame.draw.rect(surface, self.background_color, self.rect)
        pygame.draw.rect(surface, self.border_color, self.rect, 2)

        if self.font and self.options:
            text_surface = self.font.render(self.options[self.selected_index], True, self.text_color)
            text_rect = text_surface.get_rect(center=self.rect.center)
            surface.blit(text_surface, text_rect)

        if self.is_open:
            dropdown_rect = self.get_dropdown_rect()
            pygame.draw.rect(surface, self.background_color, dropdown_rect)
            pygame.draw.rect(surface, self.border_color, dropdown_rect, 2)

            mouse_pos = pygame.mouse.get_pos()
            for i, option in enumerate(self.options):
                option_rect = pygame.Rect(dropdown_rect.x,
                                        dropdown_rect.y + i * self.rect.height,
                                        dropdown_rect.width, self.rect.height)

                if option_rect.collidepoint(mouse_pos):
                    pygame.draw.rect(surface, self.hover_color, option_rect)
                elif i == self.selected_index:
                    pygame.draw.rect(surface, self.selected_color, option_rect)

                if self.font:
                    text_surface = self.font.render(option, True, self.text_color)
                    text_rect = text_surface.get_rect(center=option_rect.center)
                    surface.blit(text_surface, text_rect)


class ControlPanel:
    def __init__(self, x: int, y: int, width: int, height: int):
        self.rect = pygame.Rect(x, y, width, height)
        self.background_color = (40, 40, 40)

        control_x = x + 20
        control_width = width - 40

        self.waveform_dropdown = Dropdown(control_x, y + 30, control_width, 40,
                                        ["Sine", "Square", "Triangle", "Sawtooth"], 0)

        self.frequency_slider = Slider(control_x, y + 100, control_width, 20,
                                     1.0, 1000000.0, 1000.0, "Frequency (Hz)")

        self.amplitude_slider = Slider(control_x, y + 160, control_width, 20,
                                     0.0, 10.0, 1.0, "Amplitude (V)", 0.1)

        self.controls = [self.waveform_dropdown, self.frequency_slider, self.amplitude_slider]

    def initialize_fonts(self):
        for control in self.controls:
            control.initialize_font()

    def set_waveform_callback(self, callback: Callable[[int, str], None]):
        self.waveform_dropdown.set_callback(callback)

    def set_frequency_callback(self, callback: Callable[[float], None]):
        self.frequency_slider.set_callback(callback)

    def set_amplitude_callback(self, callback: Callable[[float], None]):
        self.amplitude_slider.set_callback(callback)

    def handle_event(self, event) -> bool:
        for control in self.controls:
            if control.handle_event(event):
                return True
        return False

    def draw(self, surface: pygame.Surface):
        pygame.draw.rect(surface, self.background_color, self.rect)
        pygame.draw.rect(surface, (100, 100, 100), self.rect, 2)

        for control in self.controls:
            control.draw(surface)