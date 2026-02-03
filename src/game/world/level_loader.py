"""Load levels from JSON."""
from __future__ import annotations
from pathlib import Path
from game.core.utils import load_json
from game.world.level import Level

LEVELS_PATH = Path("src/data/levels/levels.json")


def load_levels() -> dict[str, Level]:
    data = load_json(LEVELS_PATH)
    levels: dict[str, Level] = {}
    for level_data in data.get("levels", []):
        level = Level(
            level_id=level_data["id"],
            name=level_data["name"],
            region=level_data["region"],
            level_type=level_data["type"],
            description=level_data.get("description", ""),
            connections=level_data.get("connections", []),
            enemies=level_data.get("enemies", []),
            lore_fragments=level_data.get("lore_fragments", []),
            secrets=level_data.get("secrets", []),
            boss=level_data.get("boss"),
        )
        levels[level.level_id] = level
    return levels
