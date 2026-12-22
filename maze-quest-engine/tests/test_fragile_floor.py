import unittest
from src.mechanics.fragile_floor import FragileFloor
class FragileFloorTests(unittest.TestCase):
    def test_floor_collapses_after_step(self):
        floor=FragileFloor(1); self.assertFalse(floor.step()); self.assertFalse(floor.stable)
if __name__ == "__main__": unittest.main()
