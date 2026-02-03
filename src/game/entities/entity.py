"""Base entity class."""
from __future__ import annotations
from dataclasses import dataclass
import pygame


@dataclass
class Entity:
    name: str
    position: pygame.Vector2
    speed: float
    hp: int
    max_hp: int
    size: tuple[int, int] = (32, 32)

    def rect(self) -> pygame.Rect:
        return pygame.Rect(self.position.x, self.position.y, self.size[0], self.size[1])

    def take_damage(self, amount: int) -> None:
        self.hp = max(0, self.hp - amount)

    def is_alive(self) -> bool:
        return self.hp > 0

    def render_health_bar(self, surface: pygame.Surface, color: tuple[int, int, int]) -> None:
        bar_width = self.size[0]
        bar_height = 6
        fill_width = int((self.hp / self.max_hp) * bar_width)
        pygame.draw.rect(surface, (30, 30, 30), (self.position.x, self.position.y - 10, bar_width, bar_height))
        pygame.draw.rect(surface, color, (self.position.x, self.position.y - 10, fill_width, bar_height))
