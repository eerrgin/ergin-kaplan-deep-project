import unittest
from src.algorithms.route_cost import total_cost
class RouteCostTests(unittest.TestCase):
    def test_transition_costs_accumulate(self):
        self.assertEqual(total_cost([1,2,3],lambda a,b:b-a),2)
if __name__ == "__main__": unittest.main()
