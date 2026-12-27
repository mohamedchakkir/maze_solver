# AI Maze Solver

An interactive Pygame visualizer that generates mazes and animates how classic
search algorithms explore them. Generate a maze, choose a solver, and watch it
expand cells step by step until it reaches the goal. A side panel compares how
many cells each solver explored and how long a path it found.

## Features

- **Maze generation, animated:** Recursive Backtracker and Randomized Prim's,
  followed by a _braiding_ pass that opens some dead ends so the maze has loops
  (more than one route to the goal).
- **Five search algorithms:** BFS, DFS, Uniform Cost Search, Greedy Best-First
  Search, and A\*.
- **Replay controls:** pause and resume, change the speed (0.25x to 8x), and
  step forward or backward one cell at a time.
- **Solver comparison table:** cells explored and path length for every solver
  run on the current maze.
- **Tests** for the generators, the solvers, and the replay logic.

## Requirements

- Python 3.12 (other recent 3.x versions will probably work)
- [pygame](https://www.pygame.org/) 2.6.1

## Installation

```bash
git clone https://github.com/mohamedchakkir/ai_maze_solver.git
cd ai_maze_solver

python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

A new maze starts generating as soon as the window opens. Once it is finished,
choose a solver and press `SPACE`.

### Controls

| Key       | Action                                        |
| --------- | --------------------------------------------- |
| `1` – `5` | Select a solver (BFS, DFS, UCS, Greedy, A\*)  |
| `SPACE`   | Run the selected solver / pause / resume      |
| `←` / `→` | Step the replay back / forward one cell       |
| `+` / `-` | Speed the replay up / slow it down            |
| `C`       | Clear the current search                      |
| `R`       | New maze with the same generator              |
| `G`       | Switch to the next generator and build a maze |
| `ESC`     | Quit                                          |

## Algorithms

### Solvers

Every move costs 1, and the heuristic is the Manhattan distance to the goal.

| Solver     | Frontier                        | Shortest path? | Notes                                                 |
| ---------- | ------------------------------- | -------------- | ----------------------------------------------------- |
| **BFS**    | Queue (FIFO)                    | Yes            | Spreads out evenly in every direction                 |
| **DFS**    | Stack (LIFO)                    | No             | Follows one corridor as far as it can                 |
| **UCS**    | Priority queue on `g(n)`        | Yes            | Behaves like BFS here, since all costs are equal      |
| **Greedy** | Priority queue on `h(n)`        | No             | Heads toward the goal; loops can mislead it           |
| **A\***    | Priority queue on `g(n) + h(n)` | Yes            | Shortest path, usually exploring fewer cells than BFS |

### Generators

- **Recursive Backtracker:** a random depth-first walk that carves passages and
  backtracks at dead ends. It makes long, winding corridors.
- **Randomized Prim's:** grows the maze outward from a frontier of wall cells.
  It makes many short branches.
- **Braiding:** after generation, a share of the dead ends (`BRAID_RATIO`) is
  opened into a neighboring passage. This creates loops, so the solvers'
  differences show up more clearly.

## Project Structure

```
ai_maze_solver/
├── main.py              # Pygame window, input handling, main loop
├── config.py            # Grid size, colors, timing, braid ratio
├── maze.py              # Maze class (grid, start/goal, generation history)
├── generators/          # Maze generation algorithms (+ GENERATORS registry)
├── solvers/             # Search algorithms (+ ALGORITHMS registry)
├── states/              # SearchState / GenerationState: replay timing, no pygame
├── visualization/       # Drawing: board, generation animation, layout, panel
└── tests/               # unittest suites
```

To add a solver or generator, write a function in the right package and add a
`(display name, function)` entry to the registry in that package's
`__init__.py`. A solver takes a `Maze` and returns `(explored_cells, path)`.

## Configuration

Settings live in [`config.py`](config.py):

- `ROWS`, `COLS`: maze size (keep both odd)
- `ANIMATION_DELAY`: slowest replay speed, in ms per cell
- `REPLAY_DURATION`: target length of a full replay, in ms
- `BRAID_RATIO`: share of dead ends opened into loops (0 to 1)
- Color constants for the board and the panel

## Running the Tests

From the project folder:

```bash
python -m unittest
```

The tests check that every generator makes a connected maze, that every solver
finds a valid path (and returns an empty one when the goal is blocked), that
BFS finds the shortest path, and that the replay controls (speed changes,
stepping) behave correctly.
