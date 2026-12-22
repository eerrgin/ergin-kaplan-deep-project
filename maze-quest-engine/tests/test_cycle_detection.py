import unittest
from src.algorithms.cycle_detection import has_cycle
class CycleTests(unittest.TestCase):
    def test_tree_has_no_cycle(self): self.assertFalse(has_cycle({1:[2],2:[1]}))
    def test_triangle_has_cycle(self): self.assertTrue(has_cycle({1:[2,3],2:[1,3],3:[1,2]}))
if __name__ == "__main__": unittest.main()
