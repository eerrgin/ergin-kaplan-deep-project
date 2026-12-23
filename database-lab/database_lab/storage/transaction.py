"""WAL-backed page transactions with atomic commit visibility."""
from __future__ import annotations

import uuid


class PageTransaction:
    """Stage full-page images and commit them through WAL before buffer writes.

    A committed transaction is recoverable even if the process stops before
    data-page writes complete. This adapter is single-process and does not
    provide write-write conflict detection or transaction isolation.
    """

    def __init__(self, wal, buffer_pool, tx_id: str | None = None) -> None:
        self.wal = wal
        self.buffer_pool = buffer_pool
        self.tx_id = tx_id or uuid.uuid4().hex
        if not self.tx_id:
            raise ValueError("tx_id is required")
        self._pages: dict[int, bytes] = {}
        self._closed = False

    def write_page(self, page_id: int, data: bytes | bytearray | memoryview) -> None:
        self._ensure_open()
        if isinstance(page_id, bool) or not isinstance(page_id, int) or page_id < 0:
            raise ValueError("page_id must be a non-negative integer")
        payload = bytes(data)
        if len(payload) != self.buffer_pool.page_file.page_size:
            raise ValueError(f"page must be exactly {self.buffer_pool.page_file.page_size} bytes")
        self._pages[page_id] = payload

    def _ensure_open(self) -> None:
        if self._closed:
            raise RuntimeError("transaction is already closed")

    def commit(self) -> None:
        self._ensure_open()
        # Keep the page records, commit record and corresponding buffer writes
        # contiguous with respect to other transactions and WAL checkpoints.
        with self.wal.exclusive():
            for page_id, payload in self._pages.items():
                self.wal.append_page(self.tx_id, page_id, payload)
            self.wal.commit(self.tx_id)
            for page_id, payload in self._pages.items():
                self.buffer_pool.write_page(page_id, payload)
            self.buffer_pool.flush_all()
        self._closed = True

    def rollback(self) -> None:
        self._ensure_open()
        self._pages.clear()
        self._closed = True

    def __enter__(self) -> "PageTransaction":
        self._ensure_open()
        return self

    def __exit__(self, exc_type, exc, traceback) -> None:
        if exc_type is None:
            self.commit()
        else:
            self.rollback()
