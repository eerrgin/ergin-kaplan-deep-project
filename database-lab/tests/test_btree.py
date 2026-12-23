import random
import unittest

from database_lab import BTree


class BTreeTests(unittest.TestCase):
    def test_insert_and_search_across_splits(self):
        tree = BTree(minimum_degree=2)
        values = list(range(250))
        random.Random(7).shuffle(values)
        for value in values:
            tree.insert(value, str(value))
        self.assertEqual(len(tree), 250)
        for value in range(250):
            self.assertEqual(tree.get(value), str(value))
        self.assertEqual([key for key, _ in tree.items()], list(range(250)))

    def test_duplicate_key_replaces_value_without_changing_size(self):
        tree = BTree()
        tree.insert(4, "old")
        tree.insert(4, "new")
        self.assertEqual(tree.get(4), "new")
        self.assertEqual(len(tree), 1)

    def test_missing_key_returns_default(self):
        self.assertEqual(BTree().get(9, "missing"), "missing")

    def test_invalid_degree_is_rejected(self):
        for degree in (0, 1, True, 2.5):
            with self.subTest(degree=degree):
                with self.assertRaises(ValueError):
                    BTree(degree)


if __name__ == "__main__":
    unittest.main()
