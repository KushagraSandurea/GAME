"""Inventory and item management."""
from __future__ import annotations
from dataclasses import dataclass, field


@dataclass
class Inventory:
    items: dict[str, int] = field(default_factory=dict)

    def add(self, item_id: str, amount: int = 1) -> None:
        self.items[item_id] = self.items.get(item_id, 0) + amount

    def remove(self, item_id: str, amount: int = 1) -> None:
        if item_id not in self.items:
            return
        self.items[item_id] = max(0, self.items[item_id] - amount)
        if self.items[item_id] == 0:
            del self.items[item_id]
