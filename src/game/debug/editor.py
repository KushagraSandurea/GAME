"""Placeholder for a JSON-based level editor."""
from __future__ import annotations
from dataclasses import dataclass


@dataclass
class LevelEditor:
    active: bool = False

    def toggle(self) -> None:
        self.active = not self.active

    def update(self) -> None:
        pass

    def render(self, surface) -> None:
        pass
