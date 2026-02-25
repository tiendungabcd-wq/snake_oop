# snake_oop

A Python + Pygame Snake game built with OOP and a multi-file structure.

## Project structure

- `src/main.py` - entry point
- `src/config.py` - game configuration constants
- `src/game.py` - game loop orchestration, state transitions, collisions
- `src/snake.py` - snake movement and self-collision rules
- `src/food.py` - food model and empty-cell spawning
- `src/renderer.py` - drawing-only logic
- `src/utils.py` - shared types and helper utilities

## Requirements

- Python 3.10+
- `pygame`

## Run

1. (Optional) create and activate a virtual environment.
2. Install dependency:

   ```bash
   pip install pygame
   ```

3. Run the game from the repository root:

   ```bash
   python -m src.main
   ```

## Controls

- Move: Arrow keys or `WASD`
- Restart after game over: `R`
- Quit: `ESC` or window close button

## Gameplay details

- Grid-based movement (cell-by-cell)
- Rendering runs at 60 FPS
- Snake movement uses its own tick rate that speeds up with score
- Instant 180° reversal is blocked via a direction buffer
- Food spawns only in empty cells
- Wall collision or self-collision triggers game over
