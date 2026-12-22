import unittest
from src.mechanics.door_pair import DoorPair
class DoorPairTests(unittest.TestCase):
    def test_activation_opens_linked_pair(self):
        pair=DoorPair(); pair.activate(); self.assertTrue(pair.can_pass())
        pair.deactivate(); self.assertFalse(pair.can_pass())
if __name__ == "__main__": unittest.main()
