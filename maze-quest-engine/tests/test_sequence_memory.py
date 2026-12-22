import unittest
from src.mechanics.sequence_memory import SequenceMemory
class SequenceMemoryTests(unittest.TestCase):
    def test_observed_symbols_match_order(self):
        memory=SequenceMemory(); memory.observe("a"); memory.observe("b")
        self.assertTrue(memory.matches(["a","b"])); self.assertFalse(memory.matches(["b","a"]))
if __name__ == "__main__": unittest.main()
