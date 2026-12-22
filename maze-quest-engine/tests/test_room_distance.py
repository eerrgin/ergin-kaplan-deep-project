import unittest
from src.algorithms.room_distance import distances
class RoomDistanceTests(unittest.TestCase):
    def test_hop_counts(self):
        self.assertEqual(distances({"a":["b"],"b":["c"],"c":[]},"a"),{"a":0,"b":1,"c":2})
if __name__ == "__main__": unittest.main()
