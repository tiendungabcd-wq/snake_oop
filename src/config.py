"""Game configuration constants."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class GameConfig:
    """Static configuration for the snake game."""

    cell_size: int = 24
    grid_width: int = 30
    grid_height: int = 20

    fps: int = 60
    base_moves_per_second: float = 10.0
    speed_increase_per_food: float = 0.6
    max_moves_per_second: float = 22.0

    window_title: str = "OOP Snake"

    background_color: tuple[int, int, int] = (20, 20, 20)
    grid_line_color: tuple[int, int, int] = (35, 35, 35)
    snake_head_color: tuple[int, int, int] = (90, 220, 90)
    snake_body_color: tuple[int, int, int] = (40, 170, 40)
    food_color: tuple[int, int, int] = (230, 70, 70)
    text_color: tuple[int, int, int] = (230, 230, 230)
    game_over_color: tuple[int, int, int] = (255, 120, 120)

    @property
    def screen_width(self) -> int:
        return self.grid_width * self.cell_size

    @property
    def screen_height(self) -> int:
        return self.grid_height * self.cell_size
