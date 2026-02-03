"""Skill tree placeholder."""
from __future__ import annotations
from dataclasses import dataclass, field


@dataclass
class Skill:
    skill_id: str
    name: str
    description: str
    unlocked: bool = False


@dataclass
class SkillTree:
    skills: dict[str, Skill] = field(default_factory=dict)

    def unlock(self, skill_id: str) -> None:
        if skill_id in self.skills:
            self.skills[skill_id].unlocked = True
