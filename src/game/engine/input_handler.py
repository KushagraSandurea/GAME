"""Input handling with configurable bindings."""
from __future__ import annotations
import pygame
from dataclasses import dataclass


@dataclass
class InputState:
    move_x: float = 0.0
    move_y: float = 0.0
    dash: bool = False
    attack: bool = False
    interact: bool = False
    pause: bool = False


class InputHandler:
    def __init__(self) -> None:
        self.state = InputState()

    def process_events(self) -> InputState:
        self.state = InputState()
        keys = pygame.key.get_pressed()
        self.state.move_x = float(keys[pygame.K_d] or keys[pygame.K_RIGHT]) - float(
            keys[pygame.K_a] or keys[pygame.K_LEFT]
        )
        self.state.move_y = float(keys[pygame.K_s] or keys[pygame.K_DOWN]) - float(
            keys[pygame.K_w] or keys[pygame.K_UP]
        )
        self.state.dash = keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]
        self.state.attack = keys[pygame.K_j]
        self.state.interact = keys[pygame.K_e]
        self.state.pause = keys[pygame.K_ESCAPE]
        return self.state
