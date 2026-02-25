"""Snake entity and movement rules."""

from __future__ import annotations

from dataclasses import dataclass, field

from .utils import Direction, GridPos

UP = Direction(0, -1)
DOWN = Direction(0, 1)
LEFT = Direction(-1, 0)
RIGHT = Direction(1, 0)


@dataclass
class Snake:
    """Encapsulates snake movement and self-collision behavior."""

    segments: list[GridPos]
    direction: Direction = RIGHT
    pending_direction: Direction = RIGHT
    _grow_on_next_move: bool = field(default=False, init=False)

    @classmethod
    def create_centered(cls, grid_width: int, grid_height: int) -> "Snake":
        center = GridPos(grid_width // 2, grid_height // 2)
        return cls(segments=[center])

    @property
    def head(self) -> GridPos:
        return self.segments[0]

    def request_direction(self, new_direction: Direction) -> None:
        """Buffer a direction change while blocking instant 180-degree reversal."""
        if self._is_reverse(self.direction, new_direction):
            return
        self.pending_direction = new_direction

    def move(self) -> None:
        """Advance snake by one grid cell."""
        if not self._is_reverse(self.direction, self.pending_direction):
            self.direction = self.pending_direction

        next_head = GridPos(
            self.head.x + self.direction.dx,
            self.head.y + self.direction.dy,
        )
        self.segments.insert(0, next_head)

        if self._grow_on_next_move:
            self._grow_on_next_move = False
        else:
            self.segments.pop()

    def grow(self) -> None:
        """Grow on the next movement tick."""
        self._grow_on_next_move = True

    def self_collision(self) -> bool:
        """Return True when the head overlaps any body segment."""
        return self.head in self.segments[1:]

    @staticmethod
    def _is_reverse(current: Direction, candidate: Direction) -> bool:
        return current.dx == -candidate.dx and current.dy == -candidate.dy
