import unittest
from src.engine.quest_log import QuestLog
class QuestTests(unittest.TestCase):
    def test_completed_quest_leaves_pending_list(self):
        log=QuestLog(); log.add("key","Find the key"); log.complete("key")
        self.assertEqual(log.pending(),())
if __name__ == "__main__": unittest.main()
