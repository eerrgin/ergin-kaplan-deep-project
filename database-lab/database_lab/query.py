"""Cost-aware query planner for table scans and secondary-index ranges."""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any

from .engine import Table
from .secondary_index import SecondaryIndex


@dataclass(frozen=True)
class QueryPlan:
    operation: str
    column: str | None = None
    lower: Any = None
    upper: Any = None
    include_lower: bool = True
    include_upper: bool = True
    estimated_rows: int = 0
    estimated_cost: float = 0.0
    table_scan_cost: float = 0.0

    def explain(self) -> str:
        if self.operation == "index_range":
            return (
                f"IndexRangeScan(column={self.column!r}, lower={self.lower!r}, "
                f"upper={self.upper!r}, estimated_rows={self.estimated_rows}, "
                f"estimated_cost={self.estimated_cost:.2f}) -> PrimaryKeyLookup"
            )
        return f"TableScan(estimated_rows={self.estimated_rows}, cost={self.estimated_cost:.2f})"


class QueryPlanner:
    """Compare a simple index-lookup estimate with a full table-scan estimate."""

    def plan_range(
        self, table: Table, column: str, index: SecondaryIndex | None,
        lower: Any = None, upper: Any = None,
        *, include_lower: bool = True, include_upper: bool = True,
    ) -> QueryPlan:
        if column not in table.columns:
            raise ValueError(f"unknown column: {column}")
        total_rows = len(table)
        scan_cost = float(total_rows)
        if index is None:
            return QueryPlan("table_scan", column, lower, upper, include_lower, include_upper,
                             total_rows, scan_cost, scan_cost)
        matched = len(index.range_scan(
            lower, upper, include_lower=include_lower, include_upper=include_upper
        ))
        distinct = max(1, index.distinct_count)
        # Model tree descent, index traversal and primary-key lookups separately.
        index_cost = 1.5 + math.log2(distinct + 1) + 0.75 * matched
        if index_cost < scan_cost:
            return QueryPlan("index_range", column, lower, upper, include_lower, include_upper,
                             matched, index_cost, scan_cost)
        return QueryPlan("table_scan", column, lower, upper, include_lower, include_upper,
                         total_rows, scan_cost, scan_cost)

    def execute(self, table: Table, plan: QueryPlan, index: SecondaryIndex | None = None) -> list[dict]:
        if plan.operation == "index_range":
            if index is None:
                raise ValueError("index plan requires its secondary index")
            keys = index.range_scan(
                plan.lower, plan.upper,
                include_lower=plan.include_lower, include_upper=plan.include_upper,
            )
            rows = [row for key in keys if (row := table.get(key)) is not None]
            return [row for row in rows if self._matches(row[plan.column], plan)]
        rows = table.select()
        if plan.column is None:
            return rows
        return [row for row in rows if self._matches(row[plan.column], plan)]

    @staticmethod
    def _matches(value: Any, plan: QueryPlan) -> bool:
        if plan.lower is not None and (value < plan.lower or (value == plan.lower and not plan.include_lower)):
            return False
        if plan.upper is not None and (value > plan.upper or (value == plan.upper and not plan.include_upper)):
            return False
        return True
