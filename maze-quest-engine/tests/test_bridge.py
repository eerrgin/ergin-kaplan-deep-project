import unittest
from src.mechanics.bridge import Bridge
class BridgeTests(unittest.TestCase):
    def test_crossing_reduces_durability(self):
        bridge=Bridge(2); self.assertTrue(bridge.cross()); self.assertEqual(bridge.durability,1)
    def test_collapsed_bridge_blocks_crossing(self): self.assertFalse(Bridge(0).cross())
if __name__ == "__main__": unittest.main()
