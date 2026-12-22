import unittest
import random
from src.engine.grid import Grid
from src.algorithms.random_walk import walk
class RandomWalkTests(unittest.TestCase):
    def test_walk_is_repeatable_with_seed(self):
        grid=Grid(("...",)); self.assertEqual(walk(grid,(0,0),5,random.Random(4)),walk(grid,(0,0),5,random.Random(4)))
if __name__ == "__main__": unittest.main()
