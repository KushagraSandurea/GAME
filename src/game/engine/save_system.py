"""Save/Load handling."""
from __future__ import annotations
from dataclasses import dataclass, field
from pathlib import Path
from game.core.utils import load_json, save_json

SAVE_PATH = Path("src/data/save/save_data.json")


@dataclass
class SaveData:
    current_level_id: str = "hub_00"
    hp: int = 100
    max_hp: int = 100
    inventory: dict = field(default_factory=dict)
    skills: dict = field(default_factory=dict)
    endings_unlocked: list = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "current_level_id": self.current_level_id,
            "hp": self.hp,
            "max_hp": self.max_hp,
            "inventory": self.inventory,
            "skills": self.skills,
            "endings_unlocked": self.endings_unlocked,
        }


class SaveSystem:
    def __init__(self) -> None:
        self.data = SaveData()

    def load(self) -> SaveData:
        if SAVE_PATH.exists():
            payload = load_json(SAVE_PATH)
            self.data = SaveData(
                current_level_id=payload.get("current_level_id", "hub_00"),
                hp=payload.get("hp", 100),
                max_hp=payload.get("max_hp", 100),
                inventory=payload.get("inventory", {}),
                skills=payload.get("skills", {}),
                endings_unlocked=payload.get("endings_unlocked", []),
            )
        return self.data

    def save(self) -> None:
        save_json(SAVE_PATH, self.data.to_dict())
