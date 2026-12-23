import unittest

from database_lab import Database
from database_lab.query import QueryPlanner
from database_lab.secondary_index import SecondaryIndex


class QueryTests(unittest.TestCase):
    def setUp(self):
        self.table = Database().create_table("people", ("id", "age"), "id")
        with self.table.transaction() as tx:
            for key, age in ((1, 18), (2, 25), (3, 31), (4, 25)):
                tx.insert({"id": key, "age": age})
        self.index = SecondaryIndex()
        for row in self.table.select():
            self.index.add(row["age"], row["id"])
        self.planner = QueryPlanner()

    def test_secondary_index_supports_non_unique_exact_and_range(self):
        self.assertEqual(self.index.exact(25), {2, 4})
        self.assertEqual(set(self.index.range_scan(25, 31)), {2, 3, 4})

    def test_index_plan_returns_matching_rows(self):
        plan = self.planner.plan_range(self.table, "age", self.index, 25, 31)
        self.assertIn("IndexRangeScan", plan.explain())
        self.assertEqual({row["id"] for row in self.planner.execute(self.table, plan, self.index)}, {2, 3, 4})

    def test_table_scan_fallback_and_exclusive_bounds(self):
        plan = self.planner.plan_range(
            self.table, "age", None, 18, 31, include_lower=False, include_upper=False
        )
        self.assertEqual(plan.explain(), "TableScan")
        self.assertEqual({row["id"] for row in self.planner.execute(self.table, plan)}, {2, 4})

    def test_invalid_column_is_rejected(self):
        with self.assertRaises(ValueError):
            self.planner.plan_range(self.table, "missing", self.index, 1, 2)


if __name__ == "__main__":
    unittest.main()
