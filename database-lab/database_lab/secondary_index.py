"""Persistent non-unique B-Tree secondary index with integrity checking."""
from __future__ import annotations
import hashlib, json, os, tempfile
from pathlib import Path
from typing import Any
from .btree import BTree

class SecondaryIndex:
    """Maps a secondary-column value to primary keys using a B-Tree."""
    FORMAT = "EKSI1"
    def __init__(self) -> None:
        self._tree: BTree[Any, set[Any]] = BTree()
    def add(self, value: Any, primary_key: Any) -> None:
        keys = self._tree.get(value)
        if keys is None: self._tree.insert(value, {primary_key})
        else: keys.add(primary_key)
    def remove(self, value: Any, primary_key: Any) -> None:
        keys = self._tree.get(value)
        if keys is not None: keys.discard(primary_key)
    def exact(self, value: Any) -> set[Any]:
        return set(self._tree.get(value, set()))
    @property
    def distinct_count(self) -> int:
        return len(self._tree)
    def range_scan(self, lower: Any | None = None, upper: Any | None = None, *, include_lower: bool = True, include_upper: bool = True) -> list[Any]:
        results: list[Any] = []
        for value, keys in self._tree.items():
            if lower is not None and (value < lower or (value == lower and not include_lower)): continue
            if upper is not None and (value > upper or (value == upper and not include_upper)): continue
            results.extend(keys)
        return results
    @staticmethod
    def _canonical(payload: dict[str, Any]) -> bytes:
        return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")
    def save(self, path: str | os.PathLike[str]) -> None:
        """Atomically publish a versioned, checksummed snapshot."""
        destination = Path(path); destination.parent.mkdir(parents=True, exist_ok=True)
        entries = []
        for value, keys in self._tree.items():
            ordered = sorted(keys, key=lambda item: self._canonical({"v": item}))
            entries.append([value, ordered])
        payload = {"format": self.FORMAT, "entries": entries}
        envelope = {"payload": payload, "sha256": hashlib.sha256(self._canonical(payload)).hexdigest()}
        encoded = self._canonical(envelope) + b"\n"
        fd, temporary = tempfile.mkstemp(prefix=f".{destination.name}.", suffix=".tmp", dir=destination.parent)
        try:
            with os.fdopen(fd, "wb") as output:
                output.write(encoded); output.flush(); os.fsync(output.fileno())
            os.replace(temporary, destination)
            try:
                directory_fd = os.open(destination.parent, os.O_RDONLY)
                try: os.fsync(directory_fd)
                finally: os.close(directory_fd)
            except OSError: pass
        except Exception:
            try: os.unlink(temporary)
            except FileNotFoundError: pass
            raise
    @classmethod
    def load(cls, path: str | os.PathLike[str]) -> "SecondaryIndex":
        envelope = json.loads(Path(path).read_text(encoding="utf-8"))
        if not isinstance(envelope, dict) or not isinstance(envelope.get("payload"), dict):
            raise ValueError("invalid secondary-index snapshot envelope")
        payload = envelope["payload"]
        digest = hashlib.sha256(cls._canonical(payload)).hexdigest()
        if envelope.get("sha256") != digest: raise ValueError("secondary-index snapshot checksum mismatch")
        if payload.get("format") != cls.FORMAT or not isinstance(payload.get("entries"), list):
            raise ValueError("unsupported secondary-index snapshot format")
        index = cls()
        try:
            for entry in payload["entries"]:
                if not isinstance(entry, list) or len(entry) != 2 or not isinstance(entry[1], list):
                    raise ValueError("invalid secondary-index entry")
                for key in entry[1]: index.add(entry[0], key)
        except (TypeError, ValueError) as error:
            raise ValueError("invalid secondary-index snapshot data") from error
        return index
    @classmethod
    def rebuild(cls, table, column: str, path: str | os.PathLike[str] | None = None) -> "SecondaryIndex":
        if column not in table.columns: raise ValueError(f"unknown column: {column}")
        index = cls()
        for row in table.select(): index.add(row[column], row[table.primary_key])
        if path is not None: index.save(path)
        return index
