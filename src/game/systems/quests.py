"""Quest system placeholder."""
from __future__ import annotations
from dataclasses import dataclass, field


@dataclass
class Quest:
    quest_id: str
    name: str
    description: str
    completed: bool = False


@dataclass
class QuestLog:
    quests: dict[str, Quest] = field(default_factory=dict)

    def add_quest(self, quest: Quest) -> None:
        self.quests[quest.quest_id] = quest

    def complete_quest(self, quest_id: str) -> None:
        if quest_id in self.quests:
            self.quests[quest_id].completed = True
