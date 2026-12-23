"""Integrated durable page store: double-write, WAL, allocator and buffer pool."""
from __future__ import annotations
from pathlib import Path
from .buffer_pool import BufferPool
from .double_write import DoubleWritePageFile
from .page_allocator import PageAllocator
from .page_file import PageFile
from .recovery import recover
from .transaction import PageTransaction
from .wal import WriteAheadLog

class StorageEngine:
    """Compose storage primitives into one reopenable page-store API.

    Startup repairs a pending double-write image, redoes committed WAL page
    images, and only then loads allocator metadata. This persists pages, not
    the higher-level in-memory relational Table objects.
    """
    def __init__(self, directory: str | Path, *, page_size: int = 4096, buffer_capacity: int = 64) -> None:
        self.directory = Path(directory); self.directory.mkdir(parents=True, exist_ok=True)
        self._closed = False
        raw_pages = PageFile(self.directory / "data.pages", page_size)
        try:
            self.pages = DoubleWritePageFile(raw_pages)
            self.wal = WriteAheadLog(self.directory / "data.wal")
            self.replayed_pages = recover(self.wal, self.pages)
            self.allocator = PageAllocator(self.pages)
            self.buffer_pool = BufferPool(self.pages, buffer_capacity, wal=self.wal)
        except Exception:
            raw_pages.close()
            raise
    def _ensure_open(self) -> None:
        if self._closed: raise RuntimeError("storage engine is closed")
    def allocate_page(self) -> int:
        self._ensure_open(); page_id = self.allocator.allocate(); self.buffer_pool.invalidate(page_id); return page_id
    def free_page(self, page_id: int) -> None:
        self._ensure_open(); self.buffer_pool.invalidate(page_id); self.allocator.free(page_id)
    def read_page(self, page_id: int) -> bytes:
        self._ensure_open(); return self.buffer_pool.read_page(page_id)
    def transaction(self, tx_id: str | None = None) -> PageTransaction:
        self._ensure_open(); return PageTransaction(self.wal, self.buffer_pool, tx_id)
    def write_page(self, page_id: int, data: bytes | bytearray | memoryview) -> None:
        self._ensure_open()
        with self.transaction() as transaction: transaction.write_page(page_id, data)
    def checkpoint(self) -> int:
        self._ensure_open(); self.buffer_pool.flush_all(); return self.wal.checkpoint(self.pages)
    def close(self) -> None:
        if self._closed: return
        try:
            self.buffer_pool.flush_all(); self.wal.close()
        finally:
            self.pages.close(); self._closed = True
    def __enter__(self) -> "StorageEngine":
        self._ensure_open(); return self
    def __exit__(self, exc_type, exc, traceback) -> None: self.close()
