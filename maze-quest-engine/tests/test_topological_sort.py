import unittest
from src.algorithms.topological_sort import order
class TopologicalTests(unittest.TestCase):
    def test_prerequisite_order(self):
        result=order({"key":["door"],"door":["exit"],"exit":[]})
        self.assertLess(result.index("key"),result.index("exit"))
    def test_cycle_rejected(self):
        with self.assertRaises(ValueError): order({"a":["b"],"b":["a"]})
if __name__ == "__main__": unittest.main()
