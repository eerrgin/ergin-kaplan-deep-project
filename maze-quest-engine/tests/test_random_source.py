import unittest
from src.engine.random_source import RandomSource
class RandomSourceTests(unittest.TestCase):
    def test_seeded_sources_match(self):
        a,b=RandomSource(9),RandomSource(9)
        self.assertEqual([a.integer(1,9) for _ in range(4)],[b.integer(1,9) for _ in range(4)])
if __name__ == "__main__": unittest.main()
