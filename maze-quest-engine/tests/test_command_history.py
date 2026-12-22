import unittest
from src.engine.command_history import CommandHistory
class HistoryTests(unittest.TestCase):
    def test_history_keeps_latest_entries(self):
        history=CommandHistory(2)
        for item in ("north","east","south"): history.add(item)
        self.assertEqual(history.recent(),["east","south"])
if __name__ == "__main__": unittest.main()
