from __future__ import annotations

import random
from typing import Set, Tuple

State = Tuple[int, int]


def generate_grid(
    width: int,
    height: int,
    obstacle_ratio: float,
    start: State,
    goal: State,
    seed: int,
) -> Set[State]:
    rng = random.Random(seed)
    obstacles: Set[State] = set()

    for x in range(height):
        for y in range(width):
            cell = (x, y)
            if cell == start or cell == goal:
                continue
            if rng.random() < obstacle_ratio:
                obstacles.add(cell)

    return obstacles
