from __future__ import annotations

import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import csv
from time import perf_counter

from grid import Grid
from astar import astar
from csp_path import find_shortest_path_csp
from generate import generate_grid


def run_once(n: int, obstacle_ratio: float, seed: int, csp_max_steps: int):
    start = (0, 0)
    goal = (n - 1, n - 1)
    obstacles = generate_grid(n, n, obstacle_ratio, start, goal, seed=seed)
    grid = Grid(n, n, obstacles, start, goal)

    # --- A*
    t0 = perf_counter()
    a_path, a_metrics = astar(grid.start, grid.goal, grid.neighbors)
    t1 = perf_counter()
    a_time_ms = (t1 - t0) * 1000
    a_len = -1 if a_path is None else (len(a_path) - 1)

    # --- CSP
    t2 = perf_counter()
    c_path, c_steps = find_shortest_path_csp(
        width=grid.width,
        height=grid.height,
        obstacles=grid.obstacles,
        start=grid.start,
        goal=grid.goal,
        max_steps=csp_max_steps,
        time_limit_s=3.0,
    )
    t3 = perf_counter()
    c_time_ms = (t3 - t2) * 1000
    c_len = c_steps  # -1 if not found

    return {
        "n": n,
        "obstacle_ratio": obstacle_ratio,
        "seed": seed,
        "a_found": a_path is not None,
        "a_len": a_len,
        "a_time_ms": a_time_ms,
        "a_expanded": a_metrics["expanded"],
        "a_generated": a_metrics["generated"],
        "a_max_frontier": a_metrics["max_frontier"],
        "c_found": c_path is not None,
        "c_len": c_len,
        "c_time_ms": c_time_ms,
    }


def main():
    sizes = [10, 15, 20]
    obstacle_ratio = 0.20
    seeds = [0, 1, 2]
    csp_max_steps = 80

    rows = []
    for n in sizes:
        for seed in seeds:
            rows.append(run_once(n, obstacle_ratio, seed, csp_max_steps))

    out_path = "experiments/results.csv"
    with open(out_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} rows to {out_path}")


if __name__ == "__main__":
    main()
