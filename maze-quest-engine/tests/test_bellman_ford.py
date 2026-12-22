import unittest
from src.algorithms.bellman_ford import shortest_paths
class BellmanFordTests(unittest.TestCase):
    def test_negative_edge_without_cycle(self):
        result=shortest_paths({"s","a","b"},[("s","a",3),("a","b",-1)],"s")
        self.assertEqual(result["b"],2)
    def test_negative_cycle_rejected(self):
        with self.assertRaises(ValueError):
            shortest_paths({"a","b"},[("a","b",-2),("b","a",1)],"a")
if __name__ == "__main__": unittest.main()
