# Database Lab — B-Tree, Storage & Transactions

**Author:** Ergin Kaplan  
**Area:** Database internals, indexing, relational data modeling and transaction boundaries.

This educational module builds a small relational engine from explicit primitives. It is designed for source-level study and automated verification, not as a production database.

## Implemented components

- B-Tree map, table schema, primary-key index and staged in-memory transactions.
- Snapshot reads with optimistic serializable conflict detection at table granularity.
- Fixed-size binary disk pages with sparse zero-page reads and fsync.
- Persistent page allocator with reserved metadata page, free-list reuse and reopen support.
- Bounded LRU buffer pool with pin/unpin protection and dirty-page flushing.
- Checksummed append-only WAL and redo recovery of committed page images.
- WAL-backed page transactions: page images are logged before a durable commit record; buffer writes follow commit.
- Process-local thread safety for WAL appends and buffer-pool operations.
- Safe WAL checkpoint: committed page images are replayed and fsynced before log truncation.
- Non-unique B-Tree secondary indexes with inclusive/exclusive range scans.
- Cost-aware query planning that compares estimated index lookup work with table-scan work.

## Quick start

From the `database-lab` directory:

```python
from database_lab import Database

db = Database()
users = db.create_table("users", ("id", "name", "active"), "id")
with users.transaction() as tx:
    tx.insert({"id": 1, "name": "Ada", "active": True})
print(users.get(1))
```

## Durable page transaction and checkpoint

```python
from database_lab.storage import BufferPool, PageAllocator, PageFile, PageTransaction, WriteAheadLog

with PageFile("data.db", 4096) as pages, WriteAheadLog("data.wal") as wal:
    allocator = PageAllocator(pages)
    page_id = allocator.allocate()
    pool = BufferPool(pages, capacity=32, wal=wal)
    with PageTransaction(wal, pool) as tx:
        tx.write_page(page_id, b"A" * pages.page_size)
    wal.checkpoint(pages)
```

Page zero is reserved for allocator metadata. Data page IDs begin at one. If a process stops after the WAL commit record is durable but before a data-page write completes, call `recover(wal, pages)` on restart to redo committed page images.

## Query planning

The planner estimates candidate index hits and compares a simple index-lookup cost with a table-scan cost. Its estimates are intentionally educational and do not replace statistics histograms or a production optimizer.

## Run tests

From the repository root:

```bash
python -m unittest discover -s database-lab/tests -v
```

## Correctness and concurrency boundaries

- A transaction reads from a stable table snapshot. Commit validates a table version and rejects stale snapshots with `TransactionConflict`, preventing lost updates at table granularity.
- This is optimistic conflict detection, not row-level MVCC. Concurrent writes to unrelated rows still conflict.
- WAL append and buffer-pool cache operations are serialized between threads in one process; multi-process file locks are not implemented.
- PageTransaction holds the WAL lock across its page records, durable commit record and buffer writes.
- Checkpoint replays committed WAL images and fsyncs the data file before truncating the log. Checkpoint callers must not have unlogged dirty frames waiting in a buffer pool.
- The page allocator persists its next-page counter and free list in page zero; it is not yet transactionally coordinated with WAL.
- Secondary indexes remain in-memory and must be rebuilt after restart. Query planner estimates are heuristic.
- Torn-page protection, persistent secondary indexes, row-level isolation, crash-process injection and full ACID remain future work.

## Complexity

For a B-Tree with minimum degree *t*, search and insertion take O(log n) node visits. Table commit currently rebuilds the primary-key index, so commit is O(n log n).

Each milestone adds one explicit guarantee with focused tests. This repository is an educational implementation, not a production database.
