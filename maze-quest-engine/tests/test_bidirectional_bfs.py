import unittest
from src.algorithms.bidirectional_bfs import distance
class BidirectionalTests(unittest.TestCase):
    def test_distance_between_nodes(self):
        graph={1:[2],2:[1,3],3:[2]}
        self.assertEqual(distance(1,3,graph.get),2)
    def test_same_node(self): self.assertEqual(distance("x","x",lambda n:[]),0)
if __name__ == "__main__": unittest.main()
