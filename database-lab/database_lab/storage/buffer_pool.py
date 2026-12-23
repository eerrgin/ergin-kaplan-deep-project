"""Small LRU buffer pool with pinning and WAL-before-data flush ordering."""
from __future__ import annotations

from collections import OrderedDict
from dataclasses import dataclass

from .page_file import PageFile


class BufferPoolFull(RuntimeError):
    """Raised when every cached frame is pinned and no frame can be evicted."""


@dataclass
class _Frame:
    data: bytes
    dirty: bool = False
    pins: int = 0


class BufferPool:
    """Bounded LRU cache of pages.

    The optional WAL must expose flush(). Dirty pages are never written to the
    page file until WAL.flush() has completed successfully.
    """

    def __init__(self, page_file: PageFile, capacity: int, wal=None) -> None:
        if isinstance(capacity, bool) or not isinstance(capacity, int) or capacity < 1:
            raise ValueError("capacity must be a positive integer")
        self.page_file = page_file
        self.capacity = capacity
        self.wal = wal
        self._frames: OrderedDict[int, _Frame] = OrderedDict()

    def _flush_frame(self, frame: _Frame) -> None:
        if frame.dirty:
            if self.wal is not None:
                self.wal.flush()
            self.page_file.write_page(self._active_page_id, frame.data)
            self.page_file.flush()
            frame.dirty = False

    def _evict_if_needed(self) -> None:
        while len(self._frames) >= self.capacity:
            victim = next((pid for pid, frame in self._frames.items() if frame.pins == 0), None)
            if victim is None:
                raise BufferPoolFull("all buffer frames are pinned")
            frame = self._frames[victim]
            self._active_page_id = victim
            self._flush_frame(frame)
            del self._frames[victim]

    def read_page(self, page_id: int) -> bytes:
        frame = self._frames.get(page_id)
        if frame is None:
            self._evict_if_needed()
            frame = _Frame(self.page_file.read_page(page_id))
            self._frames[page_id] = frame
        self._frames.move_to_end(page_id)
        return frame.data

    def write_page(self, page_id: int, data: bytes | bytearray | memoryview) -> None:
        payload = bytes(data)
        if len(payload) != self.page_file.page_size:
            raise ValueError(f"page must be exactly {self.page_file.page_size} bytes")
        frame = self._frames.get(page_id)
        if frame is None:
            self._evict_if_needed()
            frame = _Frame(payload)
            self._frames[page_id] = frame
        else:
            frame.data = payload
        frame.dirty = True
        self._frames.move_to_end(page_id)

    def pin(self, page_id: int) -> bytes:
        data = self.read_page(page_id)
        self._frames[page_id].pins += 1
        return data

    def unpin(self, page_id: int) -> None:
        frame = self._frames.get(page_id)
        if frame is None or frame.pins == 0:
            raise ValueError("page is not pinned")
        frame.pins -= 1

    def flush_page(self, page_id: int) -> None:
        frame = self._frames.get(page_id)
        if frame is not None and frame.dirty:
            self._active_page_id = page_id
            self._flush_frame(frame)

    def flush_all(self) -> None:
        for page_id, frame in list(self._frames.items()):
            if frame.dirty:
                self._active_page_id = page_id
                self._flush_frame(frame)

    def __len__(self) -> int:
        return len(self._frames)
