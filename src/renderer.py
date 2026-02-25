"""Rendering-only module for drawing game state."""

from __future__ import annotations

import pygame

from .config import GameConfig
from .food import Food
from .snake import Snake


class Renderer:
    """Draws the game on screen without game logic."""

    def __init__(self, screen: pygame.Surface, config: GameConfig) -> None:
        self.screen = screen
        self.config = config
        self.font = pygame.font.SysFont("arial", 24)
        self.small_font = pygame.font.SysFont("arial", 18)

    def draw(
        self,
        snake: Snake,
        food: Food,
        score: int,
        speed: float,
        is_game_over: bool,
    ) -> None:
        self.screen.fill(self.config.background_color)
        self._draw_grid()
        self._draw_food(food)
        self._draw_snake(snake)
        self._draw_hud(score, speed)
        if is_game_over:
            self._draw_game_over()
        pygame.display.flip()

    def _draw_grid(self) -> None:
        for x in range(0, self.config.screen_width, self.config.cell_size):
            pygame.draw.line(
                self.screen,
                self.config.grid_line_color,
                (x, 0),
                (x, self.config.screen_height),
                1,
            )
        for y in range(0, self.config.screen_height, self.config.cell_size):
            pygame.draw.line(
                self.screen,
                self.config.grid_line_color,
                (0, y),
                (self.config.screen_width, y),
                1,
            )

    def _draw_snake(self, snake: Snake) -> None:
        for index, segment in enumerate(snake.segments):
            color = (
                self.config.snake_head_color
                if index == 0
                else self.config.snake_body_color
            )
            rect = pygame.Rect(
                segment.x * self.config.cell_size,
                segment.y * self.config.cell_size,
                self.config.cell_size,
                self.config.cell_size,
            )
            pygame.draw.rect(self.screen, color, rect)

    def _draw_food(self, food: Food) -> None:
        rect = pygame.Rect(
            food.position.x * self.config.cell_size,
            food.position.y * self.config.cell_size,
            self.config.cell_size,
            self.config.cell_size,
        )
        pygame.draw.rect(self.screen, self.config.food_color, rect)

    def _draw_hud(self, score: int, speed: float) -> None:
        hud_surface = self.small_font.render(
            f"Score: {score}   Speed: {speed:.1f} cells/s",
            True,
            self.config.text_color,
        )
        self.screen.blit(hud_surface, (10, 10))

    def _draw_game_over(self) -> None:
        game_over_surface = self.font.render(
            "GAME OVER", True, self.config.game_over_color
        )
        restart_surface = self.small_font.render(
            "Press R to restart or ESC to quit",
            True,
            self.config.text_color,
        )

        game_over_rect = game_over_surface.get_rect(
            center=(self.config.screen_width // 2, self.config.screen_height // 2 - 20)
        )
        restart_rect = restart_surface.get_rect(
            center=(self.config.screen_width // 2, self.config.screen_height // 2 + 15)
        )

        self.screen.blit(game_over_surface, game_over_rect)
        self.screen.blit(restart_surface, restart_rect)
