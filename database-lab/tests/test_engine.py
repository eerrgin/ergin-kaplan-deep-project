import unittest

from database_lab import Database


class EngineTests(unittest.TestCase):
    def setUp(self):
        self.database = Database()
        self.users = self.database.create_table("users", ("id", "name", "active"), "id")

    def test_transaction_commits_and_primary_key_index_finds_row(self):
        with self.users.transaction() as transaction:
            transaction.insert({"id": 10, "name": "Ada", "active": True})
            transaction.insert({"id": 20, "name": "Linus", "active": False})
        self.assertEqual(self.users.get(10)["name"], "Ada")
        self.assertEqual(len(self.users), 2)

    def test_exception_rolls_back_all_staged_changes(self):
        with self.assertRaises(RuntimeError):
            with self.users.transaction() as transaction:
                transaction.insert({"id": 1, "name": "Grace", "active": True})
                raise RuntimeError("abort")
        self.assertEqual(len(self.users), 0)

    def test_duplicate_primary_key_is_rejected(self):
        with self.users.transaction() as transaction:
            transaction.insert({"id": 1, "name": "Ada", "active": True})
        with self.assertRaises(ValueError):
            with self.users.transaction() as transaction:
                transaction.insert({"id": 1, "name": "Other", "active": False})

    def test_delete_and_upsert(self):
        with self.users.transaction() as transaction:
            transaction.insert({"id": 1, "name": "Ada", "active": True})
        with self.users.transaction() as transaction:
            self.assertTrue(transaction.delete(1))
            transaction.upsert({"id": 2, "name": "Grace", "active": True})
        self.assertIsNone(self.users.get(1))
        self.assertEqual(self.users.get(2)["name"], "Grace")

    def test_select_predicate(self):
        with self.users.transaction() as transaction:
            transaction.insert({"id": 1, "name": "Ada", "active": True})
            transaction.insert({"id": 2, "name": "Linus", "active": False})
        self.assertEqual([row["name"] for row in self.users.select(lambda row: row["active"])], ["Ada"])

    def test_invalid_schema_and_row_are_rejected(self):
        with self.assertRaises(ValueError):
            self.database.create_table("broken", ("id", "id"), "id")
        with self.assertRaises(ValueError):
            self.database.create_table("bad", ("name",), "id")
        with self.assertRaises(ValueError):
            with self.users.transaction() as transaction:
                transaction.insert({"id": None, "name": "No key", "active": True})
        with self.assertRaises(ValueError):
            with self.users.transaction() as transaction:
                transaction.insert({"id": 3, "name": "Missing column"})


if __name__ == "__main__":
    unittest.main()
