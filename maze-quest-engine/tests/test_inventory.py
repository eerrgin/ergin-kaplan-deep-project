import unittest
from src.engine.inventory import Inventory
class InventoryTests(unittest.TestCase):
    def test_counted_removal(self):
        bag=Inventory(); bag.add("coin",3); self.assertTrue(bag.remove("coin",2)); self.assertEqual(bag.count("coin"),1)
    def test_missing_item(self): self.assertFalse(Inventory().remove("key"))
if __name__ == "__main__": unittest.main()
