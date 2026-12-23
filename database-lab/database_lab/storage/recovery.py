"""Redo recovery for committed full-page WAL records."""
from __future__ import annotations

import base64

from .page_file import PageFile
from .wal import WriteAheadLog


def recover(wal: WriteAheadLog, page_file: PageFile) -> int:
    """Replay page images belonging to committed transactions.

    Uncommitted updates and a malformed/truncated WAL tail are ignored.
    Returns the number of page images replayed.
    """
    committed: set[str] = set()
    updates: list[dict] = []
    for record in wal.records():
        if record.get("type") == "page":
            updates.append(record)
        elif record.get("type") == "commit":
            committed.add(record["tx_id"])

    replayed = 0
    for record in updates:
        if record["tx_id"] not in committed:
            continue
        payload = base64.b64decode(record["data"], validate=True)
        if len(payload) != page_file.page_size:
            raise ValueError("WAL page image has an invalid size")
        page_file.write_page(record["page_id"], payload)
        replayed += 1
    if replayed:
        page_file.flush()
    return replayed
