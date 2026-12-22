import unittest
from src.algorithms.prim_generator import generate
class PrimTests(unittest.TestCase):
    def test_tree_has_one_less_edge_than_cells(self):
        self.assertEqual(len(generate(3,2)),5)
    def test_invalid_dimensions(self):
        with self.assertRaises(ValueError): generate(0,2)
if __name__ == "__main__": unittest.main()
