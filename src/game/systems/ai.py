"""AI director to orchestrate enemy behavior and spawns."""
from __future__ import annotations
from dataclasses import dataclass


@dataclass
class EnemyDirector:
    difficulty: float = 1.0

    def update(self, player, enemies, dt: float) -> None:
        for enemy in enemies:
            if not enemy.is_alive():
                continue
            if enemy.behavior == "ambush" and player.position.distance_to(enemy.position) > 320:
                enemy.speed = 80
            else:
                enemy.speed = 140 * self.difficulty
