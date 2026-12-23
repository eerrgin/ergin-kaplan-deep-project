"""Single-page double-write journal for detecting and repairing torn writes."""
from __future__ import annotations

import base64
import json
import os
import threading
import zlib
from pathlib import Path

from .page_file import PageFile


class DoubleWritePageFile:
    """PageFile-compatible wrapper with a durable one-page recovery journal.

    Before each data-page write, the complete page image is written and fsynced
    to a sidecar journal. The data page is then written and fsynced; only after
    that is the journal removed. On startup, a surviving valid journal image
    is replayed, repairing a page write interrupted by a process crash.
    """

    def __init__(self, page_file: PageFile, journal_path: str | os.PathLike[str]) -> None:
        self.page_file = page_file
        self.page_size = page_file.page_size
        self.journal_path = Path(journal_path)
        self.journal_path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.RLock()
        self._recover_pending()

    @staticmethod
    def _encode(page_id: int, payload: bytes) -> bytes:
        encoded = base64.b64encode(payload).decode("ascii")
        record = {"page_id": page_id, "data": encoded}
        canonical = json.dumps(record, sort_keys=True, separators=(",", ":")).encode("utf-8")
        envelope = {"record": record, "crc32": zlib.crc32(canonical) & 0xFFFFFFFF}
        return json.dumps(envelope, sort_keys=True, separators=(",", ":")).encode("utf-8")

    def _decode(self, raw: bytes) -> tuple[int, bytes]:
        try:
            envelope = json.loads(raw)
            record = envelope["record"]
            canonical = json.dumps(record, sort_keys=True, separators=(",", ":")).encode("utf-8")
            if envelope["crc32"] != (zlib.crc32(canonical) & 0xFFFFFFFF):
                raise ValueError("journal checksum mismatch")
            page_id = record["page_id"]
            payload = base64.b64decode(record["data"], validate=True)
            if isinstance(page_id, bool) or not isinstance(page_id, int) or page_id < 0:
                raise ValueError("invalid journal page ID")
            if len(payload) != self.page_size:
                raise ValueError("invalid journal page length")
            return page_id, payload
        except (KeyError, TypeError, ValueError, json.JSONDecodeError) as error:
            raise ValueError("corrupt double-write journal") from error

    def _sync_directory(self) -> None:
        fd = os.open(self.journal_path.parent, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)

    def _write_journal(self, page_id: int, payload: bytes) -> None:
        temporary = self.journal_path.with_name(self.journal_path.name + ".tmp")
        with temporary.open("wb") as output:
            output.write(self._encode(page_id, payload))
            output.flush()
            os.fsync(output.fileno())
        os.replace(temporary, self.journal_path)
        self._sync_directory()

    def _recover_pending(self) -> None:
        with self._lock:
            if not self.journal_path.exists():
                return
            page_id, payload = self._decode(self.journal_path.read_bytes())
            self.page_file.write_page(page_id, payload)
            self.page_file.flush()
            self.journal_path.unlink()
            self._sync_directory()

    def read_page(self, page_id: int) -> bytes:
        with self._lock:
            return self.page_file.read_page(page_id)

    def write_page(self, page_id: int, data: bytes | bytearray | memoryview) -> None:
        payload = bytes(data)
        if len(payload) != self.page_size:
            raise ValueError(f"page must be exactly {self.page_size} bytes")
        if isinstance(page_id, bool) or not isinstance(page_id, int) or page_id < 0:
            raise ValueError("page_id must be a non-negative integer")
        with self._lock:
            self._write_journal(page_id, payload)
            self.page_file.write_page(page_id, payload)
            self.page_file.flush()
            self.journal_path.unlink()
            self._sync_directory()

    def flush(self, *, sync: bool = True) -> None:
        with self._lock:
            self.page_file.flush(sync=sync)

    @property
    def page_count(self) -> int:
        return self.page_file.page_count

    def close(self) -> None:
        self.page_file.close()

    def __enter__(self) -> "DoubleWritePageFile":
        return self

    def __exit__(self, exc_type, exc, traceback) -> None:
        self.close()
