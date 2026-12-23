"""In-memory non-unique secondary index with range scans and statistics."""
from __future__ import annotations

from typing import Any

from .btree import BTree


class SecondaryIndex:
    """Maps a non-unique column value to a set of primary keys."""

    def __init__(self) -> None:
        self._tree: BTree[Any, set[Any]] = BTree()

    def add(self, value: Any, primary_key: Any) -> None:
        keys = self._tree.get(value)
        if keys is None:
            self._tree.insert(value, {primary_key})
        else:
            keys.add(primary_key)

    def remove(self, value: Any, primary_key: Any) -> None:
        keys = self._tree.get(value)
        if keys is not None:
            keys.discard(primary_key)

    def exact(self, value: Any) -> set[Any]:
        return set(self._tree.get(value, set()))

    @property
    def distinct_count(self) -> int:
        return len(self._tree)

    def range_scan(
        self, lower: Any | None = None, upper: Any | None = None,
        *, include_lower: bool = True, include_upper: bool = True,
    ) -> list[Any]:
        results: list[Any] = []
        for value, keys in self._tree.items():
            if lower is not None and (value < lower or (value == lower and not include_lower)):
                continue
            if upper is not None and (value > upper or (value == upper and not include_upper)):
                continue
            results.extend(keys)
        return results
