import unittest
from src.mechanics.mirror_beam import reflect
class MirrorTests(unittest.TestCase):
    def test_slash_reflection(self): self.assertEqual(reflect("east","/"),"north")
    def test_invalid_mirror(self):
        with self.assertRaises(ValueError): reflect("east","x")
if __name__ == "__main__": unittest.main()
