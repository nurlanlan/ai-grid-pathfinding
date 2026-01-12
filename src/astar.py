from __future__ import annotations

import heapq
from dataclasses import dataclass
from typing import Callable, Dict, List, Optional, Tuple

State = Tuple[int, int]


@dataclass(order=True)
class PQItem:
    f: int
    tie: int
    state: State


def manhattan(a: State, b: State) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def reconstruct(came_from: Dict[State, State], cur: State) -> List[State]:
    path = [cur]
    while cur in came_from:
        cur = came_from[cur]
        path.append(cur)
    path.reverse()
    return path


def astar(
    start: State,
    goal: State,
    neighbors_fn: Callable[[State], List[State]],
    h_fn: Callable[[State, State], int] = manhattan,
) -> Tuple[Optional[List[State]], Dict[str, int]]:
    """
    A* with duplicate elimination + NO reopening.
    - CLOSED: expanded states.
    - If a state is already in CLOSED, we ignore it forever (no reopening).
    """
    open_heap: List[PQItem] = []
    came_from: Dict[State, State] = {}
    g: Dict[State, int] = {start: 0}
    closed: set[State] = set()

    # Metrics 
    expanded = 0
    generated = 0
    max_frontier = 0
    tie = 0

    heapq.heappush(open_heap, PQItem(h_fn(start, goal), tie, start))
    tie += 1

    while open_heap:
        max_frontier = max(max_frontier, len(open_heap))
        current = heapq.heappop(open_heap).state

        # Duplicate elimination: skip if already expanded
        if current in closed:
            continue

        closed.add(current)
        expanded += 1

        if current == goal:
            return reconstruct(came_from, current), {
                "expanded": expanded,
                "generated": generated,
                "max_frontier": max_frontier,
                "closed_size": len(closed),
            }

        for nxt in neighbors_fn(current):
            generated += 1

            # NO reopening
            if nxt in closed:
                continue

            tentative_g = g[current] + 1  # uniform step cost
            if nxt not in g or tentative_g < g[nxt]:
                g[nxt] = tentative_g
                came_from[nxt] = current
                f = tentative_g + h_fn(nxt, goal)
                heapq.heappush(open_heap, PQItem(f, tie, nxt))
                tie += 1

    return None, {
        "expanded": expanded,
        "generated": generated,
        "max_frontier": max_frontier,
        "closed_size": len(closed),
    }
