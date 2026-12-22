import unittest
from src.engine.difficulty import EASY, NORMAL, HARD
class DifficultyTests(unittest.TestCase):
    def test_presets_have_increasing_hazard_pressure(self):
        self.assertLess(EASY.hazard_multiplier,NORMAL.hazard_multiplier)
        self.assertLess(NORMAL.hazard_multiplier,HARD.hazard_multiplier)
if __name__ == "__main__": unittest.main()
