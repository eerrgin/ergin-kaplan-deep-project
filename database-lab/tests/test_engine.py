import threading
import unittest

from database_lab import Database, TransactionConflict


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

    def test_transactions_read_from_stable_snapshot(self):
        first = self.users.transaction()
        with self.users.transaction() as second:
            second.insert({"id": 1, "name": "Ada", "active": True})
        self.assertIsNone(first.get(1))
        first.rollback()

    def test_stale_snapshot_commit_is_rejected_without_lost_update(self):
        first = self.users.transaction()
        second = self.users.transaction()
        first.insert({"id": 1, "name": "Ada", "active": True})
        second.insert({"id": 2, "name": "Grace", "active": True})
        first.commit()
        with self.assertRaises(TransactionConflict):
            second.commit()
        self.assertEqual(len(self.users), 1)
        self.assertIsNone(self.users.get(2))

    def test_concurrent_transactions_allow_only_one_snapshot_winner(self):
        barrier = threading.Barrier(2)
        outcomes = []
        def worker(key):
            tx = self.users.transaction()
            tx.insert({"id": key, "name": f"user-{key}", "active": True})
            barrier.wait()
            try:
                tx.commit()
                outcomes.append("committed")
            except TransactionConflict:
                outcomes.append("conflict")
        threads = [threading.Thread(target=worker, args=(key,)) for key in (1, 2)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        self.assertCountEqual(outcomes, ["committed", "conflict"])
        self.assertEqual(len(self.users), 1)


if __name__ == "__main__":
    unittest.main()
