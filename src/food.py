"""Food entity and spawning logic."""

from __future__ import annotations

import random
from dataclasses import dataclass

from .utils import GridPos, pick_empty_cell


@dataclass
class Food:
    """Food model that tracks position and handles respawns."""

    position: GridPos

    @classmethod
    def spawn(
        cls,
        grid_width: int,
        grid_height: int,
        occupied_cells: list[GridPos],
        rng: random.Random,
    ) -> "Food":
        position = pick_empty_cell(
            grid_width=grid_width,
            grid_height=grid_height,
            occupied_cells=occupied_cells,
            rng=rng,
        )
        return cls(position=position)

    def respawn(
        self,
        grid_width: int,
        grid_height: int,
        occupied_cells: list[GridPos],
        rng: random.Random,
    ) -> None:
        self.position = pick_empty_cell(
            grid_width=grid_width,
            grid_height=grid_height,
            occupied_cells=occupied_cells,
            rng=rng,
        )
