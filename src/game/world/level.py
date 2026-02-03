"""Level data model."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import List


@dataclass
class Level:
    level_id: str
    name: str
    region: str
    level_type: str
    description: str
    connections: List[str] = field(default_factory=list)
    enemies: List[dict] = field(default_factory=list)
    lore_fragments: List[str] = field(default_factory=list)
    secrets: List[str] = field(default_factory=list)
    boss: dict | None = None
