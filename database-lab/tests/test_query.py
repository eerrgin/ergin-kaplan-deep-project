import unittest

from database_lab import Database
from database_lab.query import QueryPlanner
from database_lab.secondary_index import SecondaryIndex


class QueryTests(unittest.TestCase):
    def setUp(self):
        self.table = Database().create_table("people", ("id", "age"), "id")
        with self.table.transaction() as tx:
            for key, age in ((1, 18), (2, 25), (3, 31), (4, 25), (5, 40), (6, 50), (7, 60), (8, 70)):
                tx.insert({"id": key, "age": age})
        self.index = SecondaryIndex.rebuild(self.table, "age")
        self.planner = QueryPlanner()

    def test_secondary_index_supports_non_unique_exact_and_range(self):
        self.assertEqual(self.index.exact(25), {2, 4})
        self.assertEqual(set(self.index.range_scan(25, 31)), {2, 3, 4})

    def test_selective_index_plan_returns_matching_rows(self):
        plan = self.planner.plan_range(self.table, "age", self.index, 60, 60)
        self.assertEqual(plan.operation, "index_range")
        self.assertIn("IndexRangeScan", plan.explain())
        self.assertEqual({row["id"] for row in self.planner.execute(self.table, plan, self.index)}, {7})

    def test_broad_range_uses_table_scan(self):
        plan = self.planner.plan_range(self.table, "age", self.index, 18, 70)
        self.assertEqual(plan.operation, "table_scan")
        self.assertIn("TableScan", plan.explain())
        self.assertEqual(len(self.planner.execute(self.table, plan, self.index)), 8)

    def test_table_scan_fallback_and_exclusive_bounds(self):
        plan = self.planner.plan_range(
            self.table, "age", None, 18, 31, include_lower=False, include_upper=False
        )
        self.assertEqual(plan.explain().split("(")[0], "TableScan")
        self.assertEqual({row["id"] for row in self.planner.execute(self.table, plan)}, {2, 4})

    def test_invalid_column_is_rejected(self):
        with self.assertRaises(ValueError):
            self.planner.plan_range(self.table, "missing", self.index, 1, 2)

    def test_secondary_index_snapshot_round_trip(self):
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "age.idx"
            self.index.save(path)
            restored = SecondaryIndex.load(path)
            self.assertEqual(restored.exact(25), {2, 4})
            self.assertEqual(set(restored.range_scan(60, 60)), {7})

    def test_secondary_index_can_be_rebuilt_from_table(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "age.idx"
            rebuilt = SecondaryIndex.rebuild(self.table, "age", path)
            self.assertEqual(SecondaryIndex.load(path).exact(25), {2, 4})
            self.assertEqual(rebuilt.distinct_count, 7)


if __name__ == "__main__":
    unittest.main()
