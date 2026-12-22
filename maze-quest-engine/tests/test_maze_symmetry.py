import unittest
from src.engine.grid import Grid
from src.algorithms.maze_symmetry import horizontal, vertical
class SymmetryTests(unittest.TestCase):
    def test_horizontal_symmetry(self): self.assertTrue(horizontal(Grid((".#.", "..."))))
    def test_vertical_symmetry(self): self.assertTrue(vertical(Grid(("###","...","###"))))
if __name__ == "__main__": unittest.main()
