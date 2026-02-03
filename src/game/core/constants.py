"""Global constants and enums."""
from enum import Enum, auto

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60

TILE_SIZE = 32

class GameState(Enum):
    MAIN_MENU = auto()
    PLAYING = auto()
    PAUSED = auto()
    GAME_OVER = auto()
    SETTINGS = auto()


class LevelType(Enum):
    STORY = "story"
    SIDE = "side"
    HIDDEN = "hidden"


class RegionType(Enum):
    HUB = "hub"
    FOREST = "forest"
    CITY = "city"
    RUINS = "ruins"
    UNDERGROUND = "underground"
    FUTURISTIC = "futuristic"
    COASTAL = "coastal"
    DESERT = "desert"
