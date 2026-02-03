"""Config values and tunables for the game."""
from dataclasses import dataclass, field


@dataclass
class AudioConfig:
    master_volume: float = 0.7
    music_volume: float = 0.6
    sfx_volume: float = 0.8


@dataclass
class ControlsConfig:
    move_up: str = "w"
    move_down: str = "s"
    move_left: str = "a"
    move_right: str = "d"
    dash: str = "left shift"
    attack: str = "j"
    interact: str = "e"
    pause: str = "escape"


@dataclass
class GameConfig:
    audio: AudioConfig = field(default_factory=AudioConfig)
    controls: ControlsConfig = field(default_factory=ControlsConfig)
    debug_mode: bool = True
