"""Dialogue system placeholder."""
from __future__ import annotations
from dataclasses import dataclass


@dataclass
class DialogueLine:
    speaker: str
    text: str


@dataclass
class Dialogue:
    lines: list[DialogueLine]
    current_index: int = 0

    def next_line(self) -> DialogueLine | None:
        if self.current_index >= len(self.lines):
            return None
        line = self.lines[self.current_index]
        self.current_index += 1
        return line
