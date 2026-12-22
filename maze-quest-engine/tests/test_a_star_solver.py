import unittest
from src.algorithms.a_star_solver import solve
class AStarTests(unittest.TestCase):
    def test_finds_goal(self):
        graph={"s":["a","b"],"a":["g"],"b":["g"],"g":[]}
        path=solve("s","g",graph.get,lambda a,b:0)
        self.assertEqual(path[0],"s"); self.assertEqual(path[-1],"g")
if __name__ == "__main__": unittest.main()
