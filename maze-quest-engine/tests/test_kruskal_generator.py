import unittest
from src.algorithms.kruskal_generator import spanning_tree
class KruskalTests(unittest.TestCase):
    def test_spanning_tree_joins_all_vertices(self):
        vertices={1,2,3}; edges=[(1,2),(2,3),(1,3)]
        self.assertEqual(len(spanning_tree(vertices,edges)),2)
if __name__ == "__main__": unittest.main()
