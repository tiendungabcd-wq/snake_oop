"""Game orchestration: state, loop, and collisions."""

from __future__ import annotations

import random

import pygame

from .config import GameConfig
from .food import Food
from .renderer import Renderer
from .snake import DOWN, LEFT, RIGHT, UP, Snake
from .utils import Direction


class Game:
    """Main game controller for the snake game."""

    def __init__(self, config: GameConfig) -> None:
        self.config = config
        self.rng = random.Random()

        pygame.init()
        self.screen = pygame.display.set_mode(
            (self.config.screen_width, self.config.screen_height)
        )
        pygame.display.set_caption(self.config.window_title)

        self.clock = pygame.time.Clock()
        self.renderer = Renderer(self.screen, self.config)

        self.running = True
        self.is_game_over = False
        self.score = 0
        self._move_accumulator = 0.0

        self.snake = Snake.create_centered(
            grid_width=self.config.grid_width,
            grid_height=self.config.grid_height,
        )
        self.food = Food.spawn(
            grid_width=self.config.grid_width,
            grid_height=self.config.grid_height,
            occupied_cells=self.snake.segments,
            rng=self.rng,
        )

        self.direction_bindings: dict[int, Direction] = {
            pygame.K_UP: UP,
            pygame.K_w: UP,
            pygame.K_DOWN: DOWN,
            pygame.K_s: DOWN,
            pygame.K_LEFT: LEFT,
            pygame.K_a: LEFT,
            pygame.K_RIGHT: RIGHT,
            pygame.K_d: RIGHT,
        }

    def run(self) -> None:
        """Run the game loop."""
        while self.running:
            delta_seconds = self.clock.tick(self.config.fps) / 1000.0
            self._handle_events()
            self._update(delta_seconds)
            self.renderer.draw(
                snake=self.snake,
                food=self.food,
                score=self.score,
                speed=self.current_moves_per_second,
                is_game_over=self.is_game_over,
            )

        pygame.quit()

    @property
    def current_moves_per_second(self) -> float:
        speed = (
            self.config.base_moves_per_second
            + self.score * self.config.speed_increase_per_food
        )
        return min(speed, self.config.max_moves_per_second)

    def _handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_r and self.is_game_over:
                    self._restart()
                elif not self.is_game_over and event.key in self.direction_bindings:
                    self.snake.request_direction(self.direction_bindings[event.key])

    def _update(self, delta_seconds: float) -> None:
        if self.is_game_over:
            return

        self._move_accumulator += delta_seconds
        seconds_per_move = 1.0 / self.current_moves_per_second

        while self._move_accumulator >= seconds_per_move:
            self._move_accumulator -= seconds_per_move
            self._step_game()

            if self.is_game_over:
                break

    def _step_game(self) -> None:
        self.snake.move()

        if self._hit_wall() or self.snake.self_collision():
            self.is_game_over = True
            return

        if self.snake.head == self.food.position:
            self.score += 1
            self.snake.grow()
            self.food.respawn(
                grid_width=self.config.grid_width,
                grid_height=self.config.grid_height,
                occupied_cells=self.snake.segments,
                rng=self.rng,
            )

    def _hit_wall(self) -> bool:
        head = self.snake.head
        return not (
            0 <= head.x < self.config.grid_width and 0 <= head.y < self.config.grid_height
        )

    def _restart(self) -> None:
        self.is_game_over = False
        self.score = 0
        self._move_accumulator = 0.0

        self.snake = Snake.create_centered(
            grid_width=self.config.grid_width,
            grid_height=self.config.grid_height,
        )
        self.food = Food.spawn(
            grid_width=self.config.grid_width,
            grid_height=self.config.grid_height,
            occupied_cells=self.snake.segments,
            rng=self.rng,
        )
