import unittest
from src.engine.map_exploration import ExplorationMap
class ExplorationTests(unittest.TestCase):
    def test_reveal_is_remembered(self):
        explored=ExplorationMap(); explored.reveal((2,4))
        self.assertTrue(explored.is_revealed((2,4)))
        self.assertEqual(explored.explored_count,1)
if __name__ == "__main__": unittest.main()
