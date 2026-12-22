import unittest
from src.engine.grid import Grid
class GridTests(unittest.TestCase):
    def test_dimensions(self): self.assertEqual(Grid(("abc","def")).width,3)
    def test_ragged_rows(self):
        with self.assertRaises(ValueError): Grid(("ab","c"))
if __name__ == "__main__": unittest.main()
