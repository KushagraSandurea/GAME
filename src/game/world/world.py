"""World and region management."""
from __future__ import annotations
import random
import pygame
from game.world.level_loader import load_levels
from game.entities.player import Player
from game.entities.enemy import Enemy
from game.systems.ai import EnemyDirector


class World:
    def __init__(self, start_level_id: str) -> None:
        self.levels = load_levels()
        self.current_level = self.levels[start_level_id]
        self.player = Player((200, 200))
        self.enemies: list[Enemy] = []
        self.enemy_director = EnemyDirector()
        self.load_level(self.current_level.level_id)

    def load_level(self, level_id: str) -> None:
        self.current_level = self.levels[level_id]
        self.enemies = []
        for enemy_def in self.current_level.enemies:
            self.enemies.append(Enemy(enemy_def["name"], (enemy_def["x"], enemy_def["y"])))
        if not self.enemies:
            for idx in range(random.randint(2, 5)):
                self.enemies.append(Enemy(f"Rogue-{idx}", (300 + idx * 80, 240)))

    def cycle_level(self, direction: int) -> None:
        level_ids = list(self.levels.keys())
        current_index = level_ids.index(self.current_level.level_id)
        next_index = (current_index + direction) % len(level_ids)
        self.load_level(level_ids[next_index])

    def update(self, dt: float, input_state) -> None:
        self.player.update(dt, input_state)
        self.enemy_director.update(self.player, self.enemies, dt)
        for enemy in self.enemies:
            enemy.update(dt, self.player)

    def render(self, surface: pygame.Surface) -> None:
        surface.fill((20, 20, 28))
        self.player.render(surface)
        for enemy in self.enemies:
            enemy.render(surface)
