"""Developer console for cheat commands."""
from __future__ import annotations
import pygame


class DebugConsole:
    def __init__(self, world) -> None:
        self.world = world
        self.visible = False
        self.font = pygame.font.SysFont("consolas", 18)
        self.buffer = ""
        self.history: list[str] = []

    def handle_event(self, event) -> None:
        if event.type == pygame.KEYDOWN and event.key == pygame.K_F1:
            self.visible = not self.visible
        if not self.visible:
            return
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                self.execute(self.buffer)
                self.buffer = ""
            elif event.key == pygame.K_BACKSPACE:
                self.buffer = self.buffer[:-1]
            else:
                self.buffer += event.unicode

    def execute(self, command: str) -> None:
        self.history.append(command)
        tokens = command.split()
        if not tokens:
            return
        if tokens[0] == "level" and len(tokens) > 1:
            level_id = tokens[1]
            if level_id in self.world.levels:
                self.world.load_level(level_id)
        if tokens[0] == "cycle" and len(tokens) > 1:
            direction = 1 if tokens[1] == "next" else -1
            self.world.cycle_level(direction)

    def render(self, surface: pygame.Surface) -> None:
        console_rect = pygame.Rect(10, 520, 800, 180)
        pygame.draw.rect(surface, (10, 10, 20), console_rect)
        pygame.draw.rect(surface, (80, 80, 120), console_rect, 2)
        buffer_text = self.font.render("> " + self.buffer, True, (200, 220, 240))
        surface.blit(buffer_text, (20, 650))
