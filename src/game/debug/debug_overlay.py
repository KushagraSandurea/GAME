"""Debug overlay for metrics and info."""
from __future__ import annotations
import pygame


class DebugOverlay:
    def __init__(self) -> None:
        self.font = pygame.font.SysFont("consolas", 18)
        self.visible = True
        self._toggle_cooldown = 0.0
        self._last_fps = 0.0

    def update(self, world, clock) -> None:
        self._toggle_cooldown = max(0.0, self._toggle_cooldown - clock.get_time() / 1000.0)
        self._last_fps = clock.get_fps()
        keys = pygame.key.get_pressed()
        if keys[pygame.K_F3] and self._toggle_cooldown == 0.0:
            self.visible = not self.visible
            self._toggle_cooldown = 0.2

    def render(self, surface: pygame.Surface) -> None:
        fps = self.font.render(f"FPS: {int(self._last_fps)}", True, (120, 250, 120))
        surface.blit(fps, (20, 50))
