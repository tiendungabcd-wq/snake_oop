"""Shared utility types and helpers."""

from __future__ import annotations

import random
from typing import Iterable, NamedTuple


class GridPos(NamedTuple):
    """A cell position on the game grid."""

    x: int
    y: int


class Direction(NamedTuple):
    """A movement direction represented as delta x/y."""

    dx: int
    dy: int


def pick_empty_cell(
    grid_width: int,
    grid_height: int,
    occupied_cells: Iterable[GridPos],
    rng: random.Random,
) -> GridPos:
    """Pick a random empty grid cell not present in occupied cells."""
    occupied_set = set(occupied_cells)
    empty_cells = [
        GridPos(x, y)
        for y in range(grid_height)
        for x in range(grid_width)
        if GridPos(x, y) not in occupied_set
    ]

    if not empty_cells:
        raise ValueError("No empty cells available.")

    return rng.choice(empty_cells)
