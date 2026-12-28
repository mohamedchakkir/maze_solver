"""
Tests for the generator algorithms.
Run all tests from the project folder with: python -m unittest
"""

import unittest

from maze import PASSAGE, Maze

from generators import GENERATORS
from generators.braid import braid
from solvers.common import get_neighbors


def reachable_cells(maze):
    """All passage cells connected to maze.start (a BFS that never stops early)."""
    seen = {maze.start}
    queue = [maze.start]

    while queue:
        current = queue.pop()
        for neighbor in get_neighbors(maze, current):
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)

    return seen


def count_loops(maze):
    """Connections beyond the cells - 1 that a maze without loops needs."""
    cells = reachable_cells(maze)
    connections = sum(len(get_neighbors(maze, cell)) for cell in cells) // 2
    return connections - (len(cells) - 1)


class GeneratorsTests(unittest.TestCase):
    def test_every_generator_makes_a_connected_maze(self):
        for name, generator in GENERATORS:
            with self.subTest(generator=name):
                maze = Maze(21, 21)
                maze.generate(generator)

                passages = {
                    (r, c)
                    for r in range(maze.rows)
                    for c in range(maze.cols)
                    if maze.grid[r][c] == PASSAGE
                }
                self.assertEqual(passages, reachable_cells(maze))

    def test_braid_creates_loops(self):
        for name, generator in GENERATORS:
            with self.subTest(generator=name):
                maze = Maze(21, 21)
                maze.generate(generator)
                self.assertEqual(count_loops(maze), 0)

                braid(maze, 1)
                self.assertGreater(count_loops(maze), 0)
