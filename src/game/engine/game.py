"""Main game loop and orchestration."""
from __future__ import annotations
import pygame
from game.core.config import GameConfig
from game.core.constants import FPS, SCREEN_HEIGHT, SCREEN_WIDTH, GameState
from game.engine.input_handler import InputHandler
from game.engine.state_machine import StateMachine
from game.engine.save_system import SaveSystem
from game.ui.menus import MainMenu, PauseMenu, SettingsMenu
from game.ui.hud import HUD
from game.world.world import World
from game.debug.debug_overlay import DebugOverlay
from game.debug.console import DebugConsole


class Game:
    def __init__(self) -> None:
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Shattered Vale")
        self.clock = pygame.time.Clock()
        self.config = GameConfig()
        self.input_handler = InputHandler()
        self.state_machine = StateMachine()
        self.save_system = SaveSystem()
        self.save_data = self.save_system.load()
        self.world = World(self.save_data.current_level_id)
        self.hud = HUD()
        self.main_menu = MainMenu(self.state_machine)
        self.pause_menu = PauseMenu(self.state_machine)
        self.settings_menu = SettingsMenu(self.state_machine, self.config)
        self.debug_overlay = DebugOverlay()
        self.debug_console = DebugConsole(self.world)
        self._level_cycle_cooldown = 0.0

    def run(self) -> None:
        running = True
        while running:
            dt = self.clock.tick(FPS) / 1000.0
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                self.debug_console.handle_event(event)

            input_state = self.input_handler.process_events()
            if input_state.pause and self.state_machine.state == GameState.PLAYING:
                self.state_machine.change_state(GameState.PAUSED)
            elif input_state.pause and self.state_machine.state == GameState.PAUSED:
                self.state_machine.change_state(GameState.PLAYING)

            self.update(dt, input_state)
            self.render()

        self.save_system.data.current_level_id = self.world.current_level.level_id
        self.save_system.save()
        pygame.quit()

    def update(self, dt: float, input_state) -> None:
        state = self.state_machine.state
        if state == GameState.MAIN_MENU:
            self.main_menu.update(dt)
        elif state == GameState.PLAYING:
            self._level_cycle_cooldown = max(0.0, self._level_cycle_cooldown - dt)
            keys = pygame.key.get_pressed()
            if self._level_cycle_cooldown == 0.0 and keys[pygame.K_PAGEUP]:
                self.world.cycle_level(1)
                self._level_cycle_cooldown = 0.25
            elif self._level_cycle_cooldown == 0.0 and keys[pygame.K_PAGEDOWN]:
                self.world.cycle_level(-1)
                self._level_cycle_cooldown = 0.25
            self.world.update(dt, input_state)
            self.hud.update(dt, self.world.player)
            self.debug_overlay.update(self.world, self.clock)
        elif state == GameState.PAUSED:
            self.pause_menu.update(dt)
        elif state == GameState.SETTINGS:
            self.settings_menu.update(dt)
        elif state == GameState.GAME_OVER:
            pass

    def render(self) -> None:
        self.screen.fill((12, 12, 16))
        state = self.state_machine.state
        if state == GameState.MAIN_MENU:
            self.main_menu.render(self.screen)
        elif state == GameState.PLAYING:
            self.world.render(self.screen)
            self.hud.render(self.screen)
            if self.debug_overlay.visible:
                self.debug_overlay.render(self.screen)
            if self.debug_console.visible:
                self.debug_console.render(self.screen)
        elif state == GameState.PAUSED:
            self.pause_menu.render(self.screen)
        elif state == GameState.SETTINGS:
            self.settings_menu.render(self.screen)

        pygame.display.flip()
