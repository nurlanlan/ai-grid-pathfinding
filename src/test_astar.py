from time import perf_counter

from grid import Grid
from astar import astar

grid = Grid(
    width=5,
    height=5,
    obstacles={(1, 1), (1, 2)},
    start=(0, 0),
    goal=(4, 4),
)

t0 = perf_counter()
path, metrics = astar(grid.start, grid.goal, grid.neighbors)
t1 = perf_counter()

print("PATH:", path)
print("PATH_LEN:", None if path is None else (len(path) - 1))
print("TIME_MS:", (t1 - t0) * 1000)
print("METRICS:", metrics)
