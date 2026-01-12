from time import perf_counter

from grid import Grid
from csp_path import find_shortest_path_csp

grid = Grid(
    width=5,
    height=5,
    obstacles={(1, 1), (1, 2)},
    start=(0, 0),
    goal=(4, 4),
)

t0 = perf_counter()
path, steps = find_shortest_path_csp(
    width=grid.width,
    height=grid.height,
    obstacles=grid.obstacles,
    start=grid.start,
    goal=grid.goal,
    max_steps=30,
    time_limit_s=3.0,
)
t1 = perf_counter()

print("CSP_PATH:", path)
print("CSP_LEN:", steps)
print("TIME_MS:", (t1 - t0) * 1000)
