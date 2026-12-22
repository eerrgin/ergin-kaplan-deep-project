import unittest
from src.engine.movement import destination
class MovementTests(unittest.TestCase):
    def test_east(self): self.assertEqual(destination((1,2),"east"),(2,2))
    def test_unknown_direction(self):
        with self.assertRaises(ValueError): destination((0,0),"up")
if __name__ == "__main__": unittest.main()
