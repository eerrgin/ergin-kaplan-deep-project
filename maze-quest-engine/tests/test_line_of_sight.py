import unittest
from src.engine.grid import Grid
from src.algorithms.line_of_sight import visible
class VisibilityTests(unittest.TestCase):
    def test_clear_line(self): self.assertTrue(visible(Grid(("....",)),(0,0),(3,0)))
    def test_wall_blocks_view(self): self.assertFalse(visible(Grid((".#..",)),(0,0),(3,0)))
if __name__ == "__main__": unittest.main()
