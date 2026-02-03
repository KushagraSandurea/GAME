"""Combat resolution and damage calculations."""
from __future__ import annotations
from dataclasses import dataclass


@dataclass
class CombatSystem:
    base_damage: int = 8

    def compute_damage(self, attacker, defender) -> int:
        return self.base_damage
