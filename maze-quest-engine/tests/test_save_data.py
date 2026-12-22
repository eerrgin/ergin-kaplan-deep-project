import unittest
from src.engine.player import Player
from src.engine.scoring import ScoreBoard
from src.engine.inventory import Inventory
from src.engine.save_data import snapshot
class SnapshotTests(unittest.TestCase):
    def test_snapshot_contains_player_and_room(self):
        data=snapshot(Player("Mira",1,2),ScoreBoard(7),"room-a",Inventory())
        self.assertEqual(data["player"]["name"],"Mira")
        self.assertEqual(data["room_id"],"room-a")
if __name__ == "__main__": unittest.main()
