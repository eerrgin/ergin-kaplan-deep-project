"""Checksummed double-write page wrapper for torn-write recovery."""
from __future__ import annotations
import os, struct, threading, zlib
from pathlib import Path

class DoubleWritePageFile:
    """One-slot durable sidecar journal; assumes one writer per data file."""
    MAGIC = b"EKDW1"
    HEADER = struct.Struct(">5sQI")
    def __init__(self, page_file, journal_path: str | os.PathLike[str] | None = None) -> None:
        self.page_file = page_file; self.path = page_file.path; self.page_size = page_file.page_size
        self.journal_path = Path(journal_path) if journal_path is not None else Path(str(self.path) + ".doublewrite")
        self.journal_path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.RLock()
        self.recover()
    @classmethod
    def _encode(cls, page_id: int, data: bytes | bytearray | memoryview) -> bytes:
        payload = bytes(data)
        if isinstance(page_id, bool) or not isinstance(page_id, int) or page_id < 0: raise ValueError("page_id must be a non-negative integer")
        if not payload: raise ValueError("page image cannot be empty")
        return cls.HEADER.pack(cls.MAGIC, page_id, zlib.crc32(payload) & 0xFFFFFFFF) + payload
    @classmethod
    def _decode(cls, blob: bytes, page_size: int) -> tuple[int, bytes]:
        if len(blob) != cls.HEADER.size + page_size: raise ValueError("invalid double-write journal length")
        magic, page_id, checksum = cls.HEADER.unpack(blob[:cls.HEADER.size]); payload = blob[cls.HEADER.size:]
        if magic != cls.MAGIC or (zlib.crc32(payload) & 0xFFFFFFFF) != checksum: raise ValueError("corrupt double-write journal")
        return page_id, payload
    def _sync_directory(self) -> None:
        try:
            fd = os.open(self.journal_path.parent, os.O_RDONLY)
            try: os.fsync(fd)
            finally: os.close(fd)
        except OSError: pass
    def recover(self) -> bool:
        with self._lock:
            if not self.journal_path.exists(): return False
            page_id, payload = self._decode(self.journal_path.read_bytes(), self.page_size)
            self.page_file.write_page(page_id, payload); self.page_file.flush()
            self.journal_path.unlink(); self._sync_directory()
            return True
    def read_page(self, page_id: int) -> bytes:
        return self.page_file.read_page(page_id)
    def write_page(self, page_id: int, data: bytes | bytearray | memoryview) -> None:
        payload = bytes(data)
        if len(payload) != self.page_size: raise ValueError(f"page must be exactly {self.page_size} bytes")
        record = self._encode(page_id, payload)
        with self._lock:
            temporary = Path(str(self.journal_path) + ".tmp")
            with temporary.open("wb") as output:
                output.write(record); output.flush(); os.fsync(output.fileno())
            os.replace(temporary, self.journal_path); self._sync_directory()
            self.page_file.write_page(page_id, payload); self.page_file.flush()
            self.journal_path.unlink(); self._sync_directory()
    def flush(self, *, sync: bool = True) -> None:
        self.page_file.flush(sync=sync)
    @property
    def page_count(self) -> int:
        return self.page_file.page_count
    def close(self) -> None:
        self.page_file.close()
    def __enter__(self) -> "DoubleWritePageFile": return self
    def __exit__(self, exc_type, exc, traceback) -> None: self.close()
