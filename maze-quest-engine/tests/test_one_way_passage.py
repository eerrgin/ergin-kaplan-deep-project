import unittest
from src.mechanics.one_way_passage import OneWayPassage
class OneWayTests(unittest.TestCase):
    def test_only_entry_side_allows_traversal(self):
        door=OneWayPassage("west","east"); self.assertEqual(door.destination_from("west"),"east")
        self.assertIsNone(door.destination_from("east"))
if __name__ == "__main__": unittest.main()
