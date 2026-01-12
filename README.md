# AI Homework – Grid Pathfinding

This project addresses the Grid Pathfinding problem and compares two Artificial Intelligence approaches:
- Heuristic search using the A* algorithm
- Declarative modeling using Constraint Satisfaction Problems (CSP)

## Project Structure
- `src/` – core implementations (grid model, A*, CSP)
- `experiments/` – experimental setup, results, and plots
- `report/` – final PDF report

## Methods
- **A\*** search with Manhattan heuristic and performance metrics
- **CSP** formulation solved with OR-Tools CP-SAT solver

## Experiments
Experiments were conducted on grids of different sizes with random obstacle configurations.
Performance was evaluated in terms of runtime, success rate, search effort, and path optimality.

## Results
The results show that A* significantly outperforms CSP in terms of runtime and scalability,
while both approaches consistently return optimal solutions when a path exists.

## How to Run
Create a virtual environment and install dependencies::
```bash
pip install -r requirements.txt
