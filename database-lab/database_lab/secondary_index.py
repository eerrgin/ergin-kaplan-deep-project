"""In-memory non-unique secondary index with durable snapshot export."""
from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from typing import Any

from .btree import BTree


class SecondaryIndex:
    """Maps a non-unique column value to primary keys.

    save/load persist a rebuildable index snapshot. The snapshot is not
    transactionally coupled to the table or WAL; rebuild it after table changes.
    """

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

    @classmethod
    def rebuild(cls, table, column: str, path: str | os.PathLike[str] | None = None) -> "SecondaryIndex":
        if column not in table.columns:
            raise ValueError(f"unknown column: {column}")
        index = cls()
        for row in table.select():
            index.add(row[column], row[table.primary_key])
        if path is not None:
            index.save(path)
        return index

    def save(self, path: str | os.PathLike[str]) -> None:
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "format": 1,
            "entries": [[value, sorted(keys)] for value, keys in self._tree.items()],
        }
        encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
        fd, temporary = tempfile.mkstemp(prefix=f".{target.name}.", suffix=".tmp", dir=target.parent)
        try:
            with os.fdopen(fd, "wb") as output:
                output.write(encoded)
                output.flush()
                os.fsync(output.fileno())
            os.replace(temporary, target)
            directory_fd = os.open(target.parent, os.O_RDONLY)
            try:
                os.fsync(directory_fd)
            finally:
                os.close(directory_fd)
        except Exception:
            try:
                os.unlink(temporary)
            except FileNotFoundError:
                pass
            raise

    @classmethod
    def load(cls, path: str | os.PathLike[str]) -> "SecondaryIndex":
        source = Path(path)
        try:
            payload = json.loads(source.read_text(encoding="utf-8"))
            if payload.get("format") != 1 or not isinstance(payload.get("entries"), list):
                raise ValueError("unsupported secondary-index snapshot")
            index = cls()
            for entry in payload["entries"]:
                if not isinstance(entry, list) or len(entry) != 2 or not isinstance(entry[1], list):
                    raise ValueError("invalid secondary-index entry")
                value, keys = entry
                for key in keys:
                    index.add(value, key)
            return index
        except (OSError, json.JSONDecodeError, TypeError, KeyError) as error:
            raise ValueError(f"cannot load secondary-index snapshot: {source}") from error
