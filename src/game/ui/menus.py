"""Menu screens and navigation."""
from __future__ import annotations
import pygame
from game.core.constants import GameState, SCREEN_HEIGHT, SCREEN_WIDTH


class MainMenu:
    def __init__(self, state_machine) -> None:
        self.state_machine = state_machine
        self.font = pygame.font.SysFont("arial", 48)
        self.small_font = pygame.font.SysFont("arial", 24)

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_RETURN]:
            self.state_machine.change_state(GameState.PLAYING)

    def render(self, surface: pygame.Surface) -> None:
        title = self.font.render("Shattered Vale", True, (220, 220, 240))
        hint = self.small_font.render("Press Enter to begin", True, (180, 180, 200))
        surface.blit(title, (SCREEN_WIDTH / 2 - title.get_width() / 2, SCREEN_HEIGHT / 2 - 80))
        surface.blit(hint, (SCREEN_WIDTH / 2 - hint.get_width() / 2, SCREEN_HEIGHT / 2))


class PauseMenu:
    def __init__(self, state_machine) -> None:
        self.state_machine = state_machine
        self.font = pygame.font.SysFont("arial", 36)

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_ESCAPE]:
            self.state_machine.change_state(GameState.PLAYING)

    def render(self, surface: pygame.Surface) -> None:
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill((10, 10, 20))
        surface.blit(overlay, (0, 0))
        text = self.font.render("Paused", True, (240, 240, 255))
        surface.blit(text, (SCREEN_WIDTH / 2 - text.get_width() / 2, SCREEN_HEIGHT / 2))


class SettingsMenu:
    def __init__(self, state_machine, config) -> None:
        self.state_machine = state_machine
        self.config = config
        self.font = pygame.font.SysFont("arial", 28)

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_ESCAPE]:
            self.state_machine.change_state(GameState.MAIN_MENU)

    def render(self, surface: pygame.Surface) -> None:
        surface.fill((15, 15, 25))
        title = self.font.render("Settings", True, (230, 230, 250))
        surface.blit(title, (50, 40))
        audio = self.font.render(f"Audio: {self.config.audio.master_volume:.1f}", True, (180, 180, 200))
        surface.blit(audio, (50, 90))
