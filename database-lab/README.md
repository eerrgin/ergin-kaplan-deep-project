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
- Checksummed append-only WAL, committed-page redo recovery and safe checkpointing.
- WAL-backed page transactions with durable commit ordering.
- Double-write page journal for recovery from interrupted/torn data-page writes.
- Process-local thread safety for WAL appends and buffer-pool operations.
- Non-unique B-Tree secondary indexes with range scans, atomic snapshot save/load and table rebuild.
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

## Durable page transaction

```python
from database_lab.storage import (
    BufferPool, DoubleWritePageFile, PageAllocator, PageFile,
    PageTransaction, WriteAheadLog,
)

with PageFile("data.db", 4096) as raw_pages:
    pages = DoubleWritePageFile(raw_pages, "data.doublewrite")
    allocator = PageAllocator(pages)
    page_id = allocator.allocate()
    with WriteAheadLog("data.wal") as wal:
        pool = BufferPool(pages, capacity=32, wal=wal)
        with PageTransaction(wal, pool) as tx:
            tx.write_page(page_id, b"A" * pages.page_size)
        wal.checkpoint(pages)
```

Page zero is reserved for allocator metadata. Data page IDs begin at one. The double-write wrapper journals a full page image before changing the data file; a surviving journal is replayed on startup.

## Secondary index snapshots

```python
from database_lab import Database
from database_lab.secondary_index import SecondaryIndex

people = Database().create_table("people", ("id", "age"), "id")
with people.transaction() as tx:
    tx.insert({"id": 1, "age": 37})
    tx.insert({"id": 2, "age": 42})

age_index = SecondaryIndex.rebuild(people, "age", "people.age.idx")
restored_index = SecondaryIndex.load("people.age.idx")
```

Snapshots are rebuildable accelerators, not transactionally coupled to table storage. Rebuild them after table changes unless the caller coordinates index publication.

## Query planning

The planner estimates candidate index hits and compares a simple index-lookup cost with a table-scan cost. Its estimates are educational heuristics, not a replacement for histograms or a production optimizer.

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
- Checkpoint replays committed WAL images and fsyncs the data file before truncating the log. Callers must not have unlogged dirty frames waiting in a buffer pool.
- The page allocator persists its next-page counter and free list in page zero; it is not yet transactionally coordinated with WAL.
- Double-write protection covers one in-flight page image per journal file and assumes a single writer per data file.
- Secondary-index snapshots are durable but not atomically coordinated with table commits. Query planner estimates are heuristic.
- Full multi-process isolation, row-level MVCC, process-kill orchestration, and full ACID remain future work.

## Complexity

For a B-Tree with minimum degree *t*, search and insertion take O(log n) node visits. Table commit currently rebuilds the primary-key index, so commit is O(n log n).

Each milestone adds one explicit guarantee with focused tests. This repository is an educational implementation, not a production database.
