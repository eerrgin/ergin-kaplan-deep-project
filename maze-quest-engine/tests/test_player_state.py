import unittest
from src.engine.player import Player
class PlayerTests(unittest.TestCase):
    def test_relocation(self):
        player=Player("Learner"); player.relocate(2,3); self.assertEqual(player.position,(2,3))
    def test_blank_name(self):
        with self.assertRaises(ValueError): Player(" ")
if __name__ == "__main__": unittest.main()
