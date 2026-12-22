import unittest
from src.algorithms.prim_mst_cost import minimum_cost
class MinimumCostTests(unittest.TestCase):
    def test_minimum_tree_cost(self):
        graph={"a":[("b",2),("c",5)],"b":[("a",2),("c",1)],"c":[("a",5),("b",1)]}
        self.assertEqual(minimum_cost(graph,"a"),3)
if __name__ == "__main__": unittest.main()
