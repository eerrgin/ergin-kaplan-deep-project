import unittest
from src.engine.achievements import AchievementBook
class AchievementTests(unittest.TestCase):
    def test_known_achievement_unlocks(self):
        book=AchievementBook(["first"]); book.unlock("first"); self.assertTrue(book.earned("first"))
    def test_unknown_achievement_rejected(self):
        with self.assertRaises(KeyError): AchievementBook().unlock("hidden")
if __name__ == "__main__": unittest.main()
