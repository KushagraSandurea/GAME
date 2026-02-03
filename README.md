# GAME: Shattered Vale (Expandable 2D RPG)

This repository contains a large-scale, modular 2D game architecture built with **Python + Pygame**. The codebase is designed for long-term development with clear systems, data-driven content, and extensible tools.

## Features
- **Massive world** split into regions/biomes with a hub world.
- **50+ levels** with main story, side quests, hidden levels.
- **Combat, stealth, exploration** play styles.
- **Inventory, skills, upgrades**, and story-driven progression.
- **Boss fights** with phases and special mechanics.
- **Lore fragments, multiple endings, secrets & ARG-style puzzles**.
- **Debug mode, developer console, and JSON-based level loading**.

## Getting Started

### 1) Requirements
- Python 3.10+
- Pygame

### 2) Install dependencies
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3) Run the game
```bash
python src/main.py
```

## VS Code Setup
- Install the **Python** extension.
- Select the `.venv` interpreter.
- Run with the debug configuration pointing to `src/main.py`.

## Controls
- **Movement:** WASD / Arrow Keys
- **Dash:** Left Shift
- **Attack:** J
- **Interact:** E
- **Pause:** Escape
- **Debug Console:** F1
- **Toggle Debug Overlay:** F3
- **Cycle Level:** PageUp/PageDown

## Project Structure
```
src/
  main.py
  game/
    core/            # constants, config, utilities
    engine/          # game loop, state machine, input, audio, save
    world/           # world, regions, levels, loaders
    entities/        # player, enemies, npc, bosses
    systems/         # combat, inventory, quests, dialog, skills, ai
    ui/              # menus, HUD
    debug/           # debug overlay, console, editor
  data/              # JSON data: levels, items, lore, dialog
  assets/            # placeholder art and audio
```

## Expanding the Game
- Add new **levels** to `src/data/levels/levels.json`.
- Create new **enemy templates** in `src/data/regions/enemies.json`.
- Add **lore fragments** in `src/data/lore/lore.json`.
- Implement **quests** and **dialog** in `src/game/systems/quests.py` and `src/game/systems/dialog.py`.

---

This project is a strong base for an indie-scale 2D RPG or action-adventure game.
