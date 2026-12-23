"""Small transactional in-memory relational engine.

Transactions stage writes privately and publish a validated candidate state
under a table lock. This gives atomic visibility within one process; it is not
durable and does not provide multi-process isolation.
"""
from __future__ import annotations

from threading import RLock
from typing import Any, Callable, Iterable

from .btree import BTree

_DELETE = object()


class Table:
    def __init__(self, name: str, columns: Iterable[str], primary_key: str) -> None:
        column_list = tuple(columns)
        if not name or not column_list or len(set(column_list)) != len(column_list):
            raise ValueError("table name and unique columns are required")
        if primary_key not in column_list:
            raise ValueError("primary_key must name a declared column")
        self.name = name
        self.columns = column_list
        self.primary_key = primary_key
        self._rows: dict[Any, dict[str, Any]] = {}
        self._index: BTree[Any, dict[str, Any]] = BTree()
        self._lock = RLock()

    def transaction(self) -> "Transaction":
        return Transaction(self)

    def get(self, key: Any) -> dict[str, Any] | None:
        with self._lock:
            row = self._index.get(key)
            return None if row is None else dict(row)

    def select(self, predicate: Callable[[dict[str, Any]], bool] | None = None) -> list[dict[str, Any]]:
        with self._lock:
            rows = [dict(row) for row in self._rows.values()]
        if predicate is not None:
            rows = [row for row in rows if predicate(row)]
        return rows

    def __len__(self) -> int:
        with self._lock:
            return len(self._rows)

    def _validate_row(self, row: dict[str, Any]) -> Any:
        if set(row) != set(self.columns):
            raise ValueError(f"row must contain exactly these columns: {self.columns}")
        key = row[self.primary_key]
        if key is None:
            raise ValueError("primary key cannot be null")
        return key

    def _publish(self, changes: dict[Any, dict[str, Any] | object]) -> None:
        with self._lock:
            candidate = dict(self._rows)
            for key, row in changes.items():
                if row is _DELETE:
                    candidate.pop(key, None)
                else:
                    candidate[key] = dict(row)  # type: ignore[arg-type]
            index: BTree[Any, dict[str, Any]] = BTree()
            for key, row in candidate.items():
                index.insert(key, row)
            self._rows = candidate
            self._index = index


class Transaction:
    """A staged table transaction. Call commit or use the context manager."""

    def __init__(self, table: Table) -> None:
        self._table = table
        self._changes: dict[Any, dict[str, Any] | object] = {}
        self._closed = False

    def _ensure_open(self) -> None:
        if self._closed:
            raise RuntimeError("transaction is already closed")

    def get(self, key: Any) -> dict[str, Any] | None:
        self._ensure_open()
        if key in self._changes:
            row = self._changes[key]
            return None if row is _DELETE else dict(row)  # type: ignore[arg-type]
        return self._table.get(key)

    def insert(self, row: dict[str, Any]) -> None:
        self._ensure_open()
        key = self._table._validate_row(row)
        if self.get(key) is not None:
            raise ValueError(f"duplicate primary key: {key!r}")
        self._changes[key] = dict(row)

    def upsert(self, row: dict[str, Any]) -> None:
        self._ensure_open()
        key = self._table._validate_row(row)
        self._changes[key] = dict(row)

    def delete(self, key: Any) -> bool:
        self._ensure_open()
        existed = self.get(key) is not None
        if existed:
            self._changes[key] = _DELETE
        return existed

    def commit(self) -> None:
        self._ensure_open()
        self._table._publish(self._changes)
        self._closed = True

    def rollback(self) -> None:
        self._ensure_open()
        self._changes.clear()
        self._closed = True

    def __enter__(self) -> "Transaction":
        self._ensure_open()
        return self

    def __exit__(self, exc_type: Any, exc: Any, traceback: Any) -> None:
        if exc_type is None:
            self.commit()
        else:
            self.rollback()


class Database:
    def __init__(self) -> None:
        self._tables: dict[str, Table] = {}

    def create_table(self, name: str, columns: Iterable[str], primary_key: str) -> Table:
        if name in self._tables:
            raise ValueError(f"table already exists: {name}")
        table = Table(name, columns, primary_key)
        self._tables[name] = table
        return table

    def table(self, name: str) -> Table:
        try:
            return self._tables[name]
        except KeyError as error:
            raise KeyError(f"unknown table: {name}") from error
