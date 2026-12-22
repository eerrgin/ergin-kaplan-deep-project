import unittest
from src.algorithms.dijkstra_solver import solve
class DijkstraTests(unittest.TestCase):
    def test_prefers_lower_total_cost(self):
        graph={"s":["a","b"],"a":["b"],"b":[]}
        costs={("s","a"):2,("s","b"):8,("a","b"):1}
        path,total=solve("s","b",graph.get,lambda a,b:costs[(a,b)])
        self.assertEqual(path,["s","a","b"]); self.assertEqual(total,3)
    def test_negative_cost_rejected(self):
        with self.assertRaises(ValueError): solve("s","t",lambda n:["t"],lambda a,b:-1)
if __name__ == "__main__": unittest.main()
