import unittest
from src.algorithms.connected_components import find_components
class ComponentsTests(unittest.TestCase):
    def test_separate_regions(self):
        groups=find_components({1:[2],2:[1],3:[]})
        self.assertEqual(len(groups),2)
if __name__ == "__main__": unittest.main()
