import unittest
from src.engine.fog_of_war import conceal
class FogTests(unittest.TestCase):
    def test_unrevealed_cells_are_hidden(self):
        self.assertEqual(conceal(("abc",),{(0,0)}),("a??",))
if __name__ == "__main__": unittest.main()
