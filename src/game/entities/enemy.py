"""Enemy types and behaviors."""
from __future__ import annotations
import random
import pygame
from game.entities.entity import Entity


class Enemy(Entity):
    def __init__(self, name: str, start_pos: tuple[int, int]) -> None:
        super().__init__(
            name=name,
            position=pygame.Vector2(start_pos),
            speed=140.0,
            hp=50,
            max_hp=50,
            size=(32, 32),
        )
        self.behavior = random.choice(["aggressive", "skittish", "ambush"])

    def update(self, dt: float, player) -> None:
        direction = player.position - self.position
        if direction.length_squared() > 0:
            direction = direction.normalize()
        if self.behavior == "aggressive":
            self.position += direction * self.speed * dt
        elif self.behavior == "skittish":
            self.position -= direction * self.speed * dt * 0.6
        elif self.behavior == "ambush":
            if direction.length() < 180:
                self.position += direction * self.speed * dt * 1.4

    def render(self, surface: pygame.Surface) -> None:
        pygame.draw.rect(surface, (220, 90, 90), self.rect())
        self.render_health_bar(surface, (220, 120, 80))
