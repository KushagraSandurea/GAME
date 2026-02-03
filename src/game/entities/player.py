"""Player entity and movement."""
from __future__ import annotations
import pygame
from game.entities.entity import Entity


class Player(Entity):
    def __init__(self, start_pos: tuple[int, int]) -> None:
        super().__init__(
            name="Player",
            position=pygame.Vector2(start_pos),
            speed=220.0,
            hp=100,
            max_hp=100,
            size=(36, 36),
        )
        self.stamina = 100
        self.inventory: dict[str, int] = {}

    def update(self, dt: float, input_state) -> None:
        velocity = pygame.Vector2(input_state.move_x, input_state.move_y)
        if velocity.length_squared() > 0:
            velocity = velocity.normalize()
        if input_state.dash and self.stamina > 10:
            velocity *= 2.0
            self.stamina = max(0, self.stamina - 40 * dt)
        else:
            self.stamina = min(100, self.stamina + 20 * dt)
        self.position += velocity * self.speed * dt

    def render(self, surface: pygame.Surface) -> None:
        pygame.draw.rect(surface, (80, 180, 255), self.rect())
        self.render_health_bar(surface, (120, 220, 120))
