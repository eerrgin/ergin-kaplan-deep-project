import unittest
from src.engine.level_progress import LevelProgress
class ProgressTests(unittest.TestCase):
    def test_completion_requires_unlock(self):
        progress=LevelProgress()
        with self.assertRaises(ValueError): progress.complete("one")
    def test_unlocked_level_can_complete(self):
        progress=LevelProgress(); progress.unlock("one"); progress.complete("one")
        self.assertTrue(progress.is_completed("one"))
if __name__ == "__main__": unittest.main()
