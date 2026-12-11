# Grid Pathfinding with A* and Constraint Satisfaction

This academic project for the Artificial Intelligence course at Sapienza University of Rome compares two ways to find a shortest path between a start and goal on a grid with obstacles. Paths use horizontal and vertical moves with unit cost.

## Algorithms

- **A*** explores cells using path cost plus Manhattan distance. The benchmark records expanded and generated states as well as runtime and path length.
- **Constraint satisfaction** encodes valid moves as constraints and searches feasible paths under a step bound and solver time limit. Its results reflect those limits.

## Reproduce the experiments

Run from the repository root with Python 3 and a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m experiments.run_experiments
python -m experiments.make_plots_and_table
```

The runner tests 10×10, 15×15, and 20×20 grids with a 20% obstacle parameter and seeds 0, 1, and 2 at each size. Both algorithms receive the same grid per trial. The CSP call uses an 80-step bound and passes a 3-second solver limit. The scripts write the CSV and figures under `experiments/`.

## Checked-in results

| Grid | A* success rate | Mean A* runtime (ms) | Mean CSP runtime (ms) | Mean path length (A* / CSP) |
| --- | ---: | ---: | ---: | ---: |
| 10×10 | 1/3 | 0.309 | 119.683 | 18 / 18 |
| 15×15 | 3/3 | 0.441 | 339.970 | 28 / 28 |
| 20×20 | 2/3 | 0.684 | 1187.612 | 38 / 38 |

A* had a lower mean runtime at each tested size. Both methods have the same reported mean path lengths on the successful runs summarized here. These are sample means from three trials per size. See the [per-trial results](experiments/results.csv) and [summary table](experiments/summary_table.csv) for the recorded data.

![Mean runtime by grid size](experiments/figures/fig1_runtime.png)

[Success rate](experiments/figures/fig2_success_rate.png) · [A* search effort](experiments/figures/fig3_astar_effort.png) · [Path length](experiments/figures/fig4_path_length.png)

## Project layout

- [`src/`](src) contains the grid and obstacle generator, A*, the CSP solver, and solver checks.
- [`experiments/`](experiments) contains the benchmark runner, plotting script, and checked-in outputs.
- [`report/`](report) contains the original academic report.
