import unittest
from src.mechanics.weight_scale import WeightScale
class WeightScaleTests(unittest.TestCase):
    def test_total_weight_must_match(self):
        scale=WeightScale(7); self.assertTrue(scale.balanced([3,4])); self.assertFalse(scale.balanced([2,4]))
if __name__ == "__main__": unittest.main()
