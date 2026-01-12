from __future__ import annotations

from typing import List, Optional, Set, Tuple
from ortools.sat.python import cp_model

State = Tuple[int, int]


def solve_path_csp(
    width: int,
    height: int,
    obstacles: Set[State],
    start: State,
    goal: State,
    steps: int,
    time_limit_s: float = 5.0,
) -> Optional[List[State]]:
    """
    Find a path with EXACTLY `steps` moves (so steps+1 states).
    Returns path as list[(x,y)] length steps+1, or None if infeasible.
    """
    model = cp_model.CpModel()

    # Variables: position at each time t
    x = [model.NewIntVar(0, height - 1, f"x_{t}") for t in range(steps + 1)]
    y = [model.NewIntVar(0, width - 1, f"y_{t}") for t in range(steps + 1)]

    # Start and goal constraints
    model.Add(x[0] == start[0])
    model.Add(y[0] == start[1])
    model.Add(x[steps] == goal[0])
    model.Add(y[steps] == goal[1])

    # Avoid obstacles using allowed assignments table
    allowed_cells = [(i, j) for i in range(height) for j in range(width) if (i, j) not in obstacles]
    for t in range(steps + 1):
        model.AddAllowedAssignments([x[t], y[t]], allowed_cells)

    # Adjacency: successive positions differ by one 4-neighbor move
    moves = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    for t in range(steps):
        dx = model.NewIntVar(-1, 1, f"dx_{t}")
        dy = model.NewIntVar(-1, 1, f"dy_{t}")
        model.Add(dx == x[t + 1] - x[t])
        model.Add(dy == y[t + 1] - y[t])
        model.AddAllowedAssignments([dx, dy], moves)

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_limit_s

    status = solver.Solve(model)
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None

    return [(solver.Value(x[t]), solver.Value(y[t])) for t in range(steps + 1)]


def find_shortest_path_csp(
    width: int,
    height: int,
    obstacles: Set[State],
    start: State,
    goal: State,
    max_steps: int = 60,
    time_limit_s: float = 5.0,
) -> Tuple[Optional[List[State]], int]:
    """
    Try steps=0..max_steps and return the first feasible path and its steps.
    """
    for steps in range(max_steps + 1):
        path = solve_path_csp(width, height, obstacles, start, goal, steps, time_limit_s=time_limit_s)
        if path is not None:
            return path, steps
    return None, -1
