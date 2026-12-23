"""Append-only JSONL write-ahead log with checksums and safe page checkpoints."""
from __future__ import annotations

import base64
import json
import os
import threading
import zlib
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator


class WriteAheadLog:
    """Durable append-only log; operations are serialized within this process."""

    def __init__(self, path: str | os.PathLike[str]) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._file = self.path.open("a+b")
        self._lock = threading.RLock()
        self._lsn = sum(1 for _ in self.records())

    @staticmethod
    def _encode(record: dict) -> bytes:
        body = json.dumps(record, sort_keys=True, separators=(",", ":")).encode("utf-8")
        envelope = {"record": record, "crc32": zlib.crc32(body) & 0xFFFFFFFF}
        return json.dumps(envelope, sort_keys=True, separators=(",", ":")).encode("utf-8") + b"\n"

    @contextmanager
    def exclusive(self):
        """Serialize a multi-record transaction or checkpoint against other WAL writers."""
        with self._lock:
            yield

    def _append(self, record: dict, *, sync: bool) -> int:
        with self._lock:
            self._lsn += 1
            record = {"lsn": self._lsn, **record}
            self._file.seek(0, os.SEEK_END)
            self._file.write(self._encode(record))
            self._file.flush()
            if sync:
                os.fsync(self._file.fileno())
            return self._lsn

    def append_page(self, tx_id: str, page_id: int, data: bytes) -> int:
        if not tx_id or isinstance(page_id, bool) or not isinstance(page_id, int) or page_id < 0:
            raise ValueError("tx_id and non-negative integer page_id are required")
        return self._append({
            "type": "page", "tx_id": tx_id, "page_id": page_id,
            "data": base64.b64encode(data).decode("ascii"),
        }, sync=False)

    def commit(self, tx_id: str) -> int:
        if not tx_id:
            raise ValueError("tx_id is required")
        return self._append({"type": "commit", "tx_id": tx_id}, sync=True)

    def flush(self) -> None:
        with self._lock:
            self._file.flush()
            os.fsync(self._file.fileno())

    def checkpoint(self, page_file) -> int:
        """Redo committed images, fsync data pages, then safely truncate the WAL.

        The WAL lock excludes concurrent commits throughout the checkpoint.
        Data is durable before log truncation, so a crash before truncation is
        harmless (replay is idempotent). Callers must not have unlogged dirty
        frames waiting in a buffer pool.
        """
        with self._lock:
            from .recovery import recover

            replayed = recover(self, page_file)
            page_file.flush()
            self._file.seek(0)
            self._file.truncate(0)
            self._file.flush()
            os.fsync(self._file.fileno())
            self._lsn = 0
            return replayed

    def records(self) -> Iterator[dict]:
        with self._lock:
            self._file.flush()
            with self.path.open("rb") as source:
                for line in source:
                    try:
                        envelope = json.loads(line)
                        record = envelope["record"]
                        expected = zlib.crc32(
                            json.dumps(record, sort_keys=True, separators=(",", ":")).encode("utf-8")
                        ) & 0xFFFFFFFF
                        if envelope.get("crc32") != expected:
                            break
                        yield record
                    except (ValueError, KeyError, TypeError):
                        break

    def close(self) -> None:
        with self._lock:
            if not self._file.closed:
                self.flush()
                self._file.close()

    def __enter__(self) -> "WriteAheadLog":
        return self

    def __exit__(self, exc_type, exc, traceback) -> None:
        self.close()
