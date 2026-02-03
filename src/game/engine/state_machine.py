"""Game state management."""
from dataclasses import dataclass
from game.core.constants import GameState


@dataclass
class StateMachine:
    state: GameState = GameState.MAIN_MENU

    def change_state(self, new_state: GameState) -> None:
        self.state = new_state
