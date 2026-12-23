import unittest

from src.engine.grid import Grid
from src.algorithms.flood_fill import collect


class FloodFillTests(unittest.TestCase):
    def test_collects_connected_region(self):
        # The bottom row is blocked, so the four upper cells form one region.
        cells = collect(Grid(("..#", "..#", "###")), (0, 0), ".")
        self.assertEqual(len(cells), 4)

    def test_rejects_start_outside_matching_region(self):
        cells = collect(Grid(("..#", "..#", "###")), (2, 0), ".")
        self.assertEqual(cells, set())


if __name__ == "__main__":
    unittest.main()
