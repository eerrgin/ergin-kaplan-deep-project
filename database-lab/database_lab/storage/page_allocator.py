"""Persistent free-list page allocator stored in reserved metadata page zero."""
from __future__ import annotations

import json
from threading import RLock

from .page_file import PageFile


class PageAllocator:
    """Allocate and free page IDs while persisting allocator metadata.

    Page zero is reserved for metadata. User data pages begin at page one.
    Metadata is a compact JSON record padded to the configured page size.
    """

    MAGIC = b"EKPA1\n"

    def __init__(self, page_file: PageFile) -> None:
        self.page_file = page_file
        self._lock = RLock()
        raw = page_file.read_page(0)
        if raw.startswith(self.MAGIC):
            try:
                state = json.loads(raw[len(self.MAGIC):].rstrip(b"\0"))
                self._next_page = int(state["next_page"])
                self._free_pages = set(int(page) for page in state["free_pages"])
                if self._next_page < 1 or any(p < 1 or p >= self._next_page for p in self._free_pages):
                    raise ValueError("invalid allocator metadata")
            except (ValueError, TypeError, KeyError, json.JSONDecodeError) as error:
                raise ValueError("corrupt page allocator metadata") from error
        else:
            if any(raw):
                raise ValueError("page zero is occupied by unknown metadata")
            self._next_page = 1
            self._free_pages: set[int] = set()
            self._persist()

    def _persist(self) -> None:
        payload = self.MAGIC + json.dumps(
            {"next_page": self._next_page, "free_pages": sorted(self._free_pages)},
            separators=(",", ":"),
        ).encode("utf-8")
        if len(payload) > self.page_file.page_size:
            raise RuntimeError("allocator metadata exceeds one page")
        self.page_file.write_page(0, payload + bytes(self.page_file.page_size - len(payload)))
        self.page_file.flush()

    def allocate(self) -> int:
        with self._lock:
            if self._free_pages:
                page_id = min(self._free_pages)
                self._free_pages.remove(page_id)
            else:
                page_id = self._next_page
                self._next_page += 1
            self.page_file.write_page(page_id, bytes(self.page_file.page_size))
            self._persist()
            return page_id

    def free(self, page_id: int) -> None:
        if isinstance(page_id, bool) or not isinstance(page_id, int) or page_id < 1:
            raise ValueError("only allocated data page IDs can be freed")
        with self._lock:
            if page_id >= self._next_page or page_id in self._free_pages:
                raise ValueError(f"page {page_id} is not currently allocated")
            self._free_pages.add(page_id)
            self._persist()

    @property
    def allocated_count(self) -> int:
        with self._lock:
            return self._next_page - 1 - len(self._free_pages)

    @property
    def free_count(self) -> int:
        with self._lock:
            return len(self._free_pages)
