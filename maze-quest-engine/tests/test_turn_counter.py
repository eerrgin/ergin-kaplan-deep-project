import unittest
from src.engine.turn_counter import TurnCounter
class TurnTests(unittest.TestCase):
    def test_advances_by_requested_amount(self):
        turns=TurnCounter(); self.assertEqual(turns.advance(3),3)
    def test_rejects_zero_increment(self):
        with self.assertRaises(ValueError): TurnCounter().advance(0)
if __name__ == "__main__": unittest.main()
