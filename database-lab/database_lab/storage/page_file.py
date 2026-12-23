"""Fixed-size page file backed by a binary file."""
from __future__ import annotations

import os
from pathlib import Path


class PageFile:
    """Read and write fixed-size pages addressed by zero-based page IDs."""

    def __init__(self, path: str | os.PathLike[str], page_size: int = 4096) -> None:
        if isinstance(page_size, bool) or not isinstance(page_size, int) or page_size < 128:
            raise ValueError("page_size must be an integer >= 128")
        self.path = Path(path)
        self.page_size = page_size
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.touch(exist_ok=True)
        self._file = self.path.open("r+b")

    def _offset(self, page_id: int) -> int:
        if isinstance(page_id, bool) or not isinstance(page_id, int) or page_id < 0:
            raise ValueError("page_id must be a non-negative integer")
        return page_id * self.page_size

    def read_page(self, page_id: int) -> bytes:
        offset = self._offset(page_id)
        self._file.seek(0, os.SEEK_END)
        if offset >= self._file.tell():
            return bytes(self.page_size)
        self._file.seek(offset)
        data = self._file.read(self.page_size)
        if len(data) < self.page_size:
            data += bytes(self.page_size - len(data))
        return data

    def write_page(self, page_id: int, data: bytes | bytearray | memoryview) -> None:
        offset = self._offset(page_id)
        payload = bytes(data)
        if len(payload) != self.page_size:
            raise ValueError(f"page must be exactly {self.page_size} bytes")
        self._file.seek(offset)
        self._file.write(payload)

    def flush(self, *, sync: bool = True) -> None:
        self._file.flush()
        if sync:
            os.fsync(self._file.fileno())

    @property
    def page_count(self) -> int:
        self._file.seek(0, os.SEEK_END)
        return (self._file.tell() + self.page_size - 1) // self.page_size

    def close(self) -> None:
        if not self._file.closed:
            self.flush()
            self._file.close()

    def __enter__(self) -> "PageFile":
        return self

    def __exit__(self, exc_type, exc, traceback) -> None:
        self.close()
