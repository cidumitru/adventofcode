from pathlib import Path
from unittest import TestCase
import unittest

from aoc3 import find_squares


def to_matrix(grid_str: str) -> list[list[str]]:
    return [list(row) for row in grid_str.strip().splitlines()]


# Maps containing 1 square (any rotation)
one_square_axis_aligned = to_matrix("""
#...#
.....
.....
.....
#...#
""")

one_square_tilted_5x5 = to_matrix("""
.#...
....#
.....
#....
...#.
""")

one_square_diamond = to_matrix("""
..#..
.....
#...#
.....
..#..
""")

one_square_tilted_7x7 = to_matrix("""
....#..
.......
#......
.......
......#
.......
..#....
""")

# Maps containing 6 squares (4 small, 1 medium, 1 large)
six_squares_axis_aligned = to_matrix("""
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
""")

six_squares_rotated = to_matrix("""
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
""")

# Map containing 5 squares
five_squares_noisy_grid = to_matrix("""
#.###
.##.#
##.##
.#.#.
.##.#
""")

# Map containing 196 squares
one_hundred_ninety_six_squares_full_grid = to_matrix("""
#######
#######
#######
#######
#######
#######
#######
""")

full_grid = to_matrix((Path(__file__).parent / "input.txt").read_text())

class TestFindSquares(TestCase):
    def test_one_square_axis_aligned(self):
        self.assertEqual(find_squares(one_square_axis_aligned), 1)

    def test_one_square_tilted_5x5(self):
        self.assertEqual(find_squares(one_square_tilted_5x5), 1)

    def test_one_square_diamond(self):
        self.assertEqual(find_squares(one_square_diamond), 1)

    def test_one_square_tilted_7x7(self):
        self.assertEqual(find_squares(one_square_tilted_7x7), 1)

    def test_six_squares_axis_aligned(self):
        self.assertEqual(find_squares(six_squares_axis_aligned), 6)

    def test_six_squares_rotated(self):
        self.assertEqual(find_squares(six_squares_rotated), 6)

    def test_five_squares_noisy_grid(self):
        self.assertEqual(find_squares(five_squares_noisy_grid), 5)

    def test_one_hundred_ninety_six_squares_full_grid(self):
        self.assertEqual(find_squares(one_hundred_ninety_six_squares_full_grid), 196)

    def test_full(self):
        self.assertEqual(find_squares(full_grid), 1696)

if __name__ == "__main__":
    unittest.main()