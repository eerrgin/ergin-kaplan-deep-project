import unittest
from src.engine.grid import Grid
from src.algorithms.dead_end_detector import dead_ends

class DeadEndTests(unittest.TestCase):
    def test_finds_single_exit_cell(self):
        self.assertIn((2, 0), dead_ends(Grid(("##.", "##."))))

if __name__ == "__main__":
    unittest.main()
