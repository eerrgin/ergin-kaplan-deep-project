import unittest
from src.mechanics.sequence_lock import SequenceLock
class SequenceLockTests(unittest.TestCase):
    def test_exact_sequence_opens(self): self.assertTrue(SequenceLock([2,4,6]).attempt([2,4,6]))
    def test_wrong_order_fails(self): self.assertFalse(SequenceLock([2,4,6]).attempt([6,4,2]))
if __name__ == "__main__": unittest.main()
