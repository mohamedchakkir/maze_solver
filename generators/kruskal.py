import random

from maze import CARVE, PASSAGE


def find(parent, cell):
    """Return the leader of the island that cell belongs to."""
    while parent[cell] != cell:
        parent[cell] = parent[parent[cell]]
        cell = parent[cell]
    return cell


def union(parent, a, b):
    """Merge the islands of a and b."""
    leader_a = find(parent, a)
    leader_b = find(parent, b)
    parent[leader_a] = leader_b


def kruskal(maze):
    """Randomized Kruskal's algorithm (merges islands of cells)"""

    maze.grid = maze.create_empty_grid()

    walls = []
    parent = {}

    for row in range(1, maze.rows, 2):
        for col in range(1, maze.cols, 2):

            parent[(row, col)] = (row, col)

            if col + 2 < maze.cols:
                right = (row, col + 2)
                walls.append(((row, col), right))

            if row + 2 < maze.rows:
                down = (row + 2, col)
                walls.append(((row, col), down))

    random.shuffle(walls)

    maze.generation_steps = []

    for a, b in walls:
        leader_a = find(parent, a)
        leader_b = find(parent, b)
        if leader_a != leader_b:
            union(parent, a, b)
            wall = ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)
            maze.grid[a[0]][a[1]] = PASSAGE         # open the first cell
            maze.grid[b[0]][b[1]] = PASSAGE         # open the second cell
            # open the wall between them
            maze.grid[wall[0]][wall[1]] = PASSAGE
            maze.generation_steps.append((CARVE, (a, wall, b)))
