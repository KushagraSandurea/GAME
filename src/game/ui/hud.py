"""HUD rendering."""
from __future__ import annotations
import pygame


class HUD:
    def __init__(self) -> None:
        self.font = pygame.font.SysFont("arial", 20)

    def update(self, dt: float, player) -> None:
        pass

    def render(self, surface: pygame.Surface) -> None:
        text = self.font.render("HUD: Inventory, Skills, Objectives", True, (200, 200, 210))
        surface.blit(text, (20, 20))
