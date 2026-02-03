"""Audio system wrapper."""
from __future__ import annotations
import pygame
from game.core.config import AudioConfig


class AudioSystem:
    def __init__(self, config: AudioConfig) -> None:
        self.config = config
        pygame.mixer.init()
        pygame.mixer.music.set_volume(self.config.music_volume)

    def play_music(self, path: str, loop: bool = True) -> None:
        pygame.mixer.music.load(path)
        pygame.mixer.music.play(-1 if loop else 0)

    def stop_music(self) -> None:
        pygame.mixer.music.stop()

    def play_sfx(self, path: str) -> None:
        sfx = pygame.mixer.Sound(path)
        sfx.set_volume(self.config.sfx_volume)
        sfx.play()
