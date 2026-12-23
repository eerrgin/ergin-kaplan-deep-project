"""Tiny explainable query planner for table scans and secondary-index ranges."""
from __future__ import annotations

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

    def explain(self) -> str:
        if self.operation == "index_range":
            return (
                f"IndexRangeScan(column={self.column!r}, lower={self.lower!r}, "
                f"upper={self.upper!r}) -> PrimaryKeyLookup"
            )
        return "TableScan"


class QueryPlanner:
    """Chooses an index range scan when a matching index is supplied."""

    def plan_range(
        self, table: Table, column: str, index: SecondaryIndex | None,
        lower: Any = None, upper: Any = None,
        *, include_lower: bool = True, include_upper: bool = True,
    ) -> QueryPlan:
        if column not in table.columns:
            raise ValueError(f"unknown column: {column}")
        if index is not None:
            return QueryPlan("index_range", column, lower, upper, include_lower, include_upper)
        return QueryPlan("table_scan", column, lower, upper, include_lower, include_upper)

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
