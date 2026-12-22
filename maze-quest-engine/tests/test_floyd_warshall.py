import unittest
from src.algorithms.floyd_warshall import all_pairs
class FloydWarshallTests(unittest.TestCase):
    def test_indirect_route(self):
        d=all_pairs(["a","b","c"],[("a","b",2),("b","c",3)])
        self.assertEqual(d["a"]["c"],5)
if __name__ == "__main__": unittest.main()
