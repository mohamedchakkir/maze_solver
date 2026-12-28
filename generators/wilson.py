import random

from maze import CARVE, PASSAGE
from generators.common import get_unvisited_neighbors


def random_walk(maze, start, in_maze):
    """Wander from start until reaching the maze. Returns the last exit from each cell."""
    next_cell = {}
    cell = start

    while cell not in in_maze:
        random_cell = random.choice(get_unvisited_neighbors(maze, cell, set()))
        next_cell[cell] = random_cell
        cell = next_cell[cell]
    return next_cell


def wilson(maze):
    """Wilson's algorithm (loop-erased random walks)"""

    maze.grid = maze.create_empty_grid()

    cells = []
    for row in range(1, maze.rows, 2):
        for col in range(1, maze.cols, 2):
            cells.append((row, col))

    random.shuffle(cells)

    first = cells[0]
    in_maze = {first}
    maze.grid[first[0]][first[1]] = PASSAGE
    maze.generation_steps = [(CARVE, (first,))]

    for start in cells:
        next_cell = random_walk(maze, start, in_maze)

        cell = start
        while cell not in in_maze:
            following = next_cell[cell]
            wall = ((cell[0] + following[0]) // 2,
                    (cell[1] + following[1]) // 2)
            maze.grid[cell[0]][cell[1]] = PASSAGE
            maze.grid[wall[0]][wall[1]] = PASSAGE
            in_maze.add(cell)
            maze.generation_steps.append((CARVE, (cell, wall)))
            cell = following
