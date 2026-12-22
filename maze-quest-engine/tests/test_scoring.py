import unittest
from src.engine.scoring import ScoreBoard
class ScoreTests(unittest.TestCase):
    def test_penalty_floor(self): self.assertEqual(ScoreBoard(2).penalize(8),0)
    def test_award(self): self.assertEqual(ScoreBoard().award(5),5)
if __name__ == "__main__": unittest.main()
