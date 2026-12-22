import unittest
from src.engine.grid import Grid
from src.algorithms.flood_fill import collect
class FloodFillTests(unittest.TestCase):
    def test_collects_connected_region(self):
        cells=collect(Grid(("..#","..#","#..")),(0,0),".")
        self.assertEqual(len(cells),4)
if __name__ == "__main__": unittest.main()
