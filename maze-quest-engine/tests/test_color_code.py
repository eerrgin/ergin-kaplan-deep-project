import unittest
from src.mechanics.color_code import ColorCode
class ColorCodeTests(unittest.TestCase):
    def test_code_ignores_letter_case(self): self.assertTrue(ColorCode(["Red","Blue"]).check(["red","BLUE"]))
if __name__ == "__main__": unittest.main()
