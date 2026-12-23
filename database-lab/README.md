# Database Lab — B-Tree & Transactions

**Author:** Ergin Kaplan  
**Area:** Database internals, indexing, relational data modeling and transaction boundaries.

This educational module builds a small relational engine from explicit primitives. It is designed for source-level study and automated verification, not as a production database.

## Implemented components

- B-Tree map, table schema, primary-key index and staged in-memory transactions.
- Atomic in-process publication and rollback for the in-memory table engine.
- Fixed-size binary disk pages with sparse zero-page reads and fsync.
- Bounded LRU buffer pool with pin/unpin protection and dirty-page flushing.
- Checksummed append-only WAL and redo recovery of committed page images.
- WAL-backed page transactions: page images are logged before a durable commit record; buffer writes follow commit.
- Process-local thread safety for WAL appends and buffer-pool operations.
- Safe WAL checkpoint: committed page images are replayed and fsynced before log truncation.
- Non-unique B-Tree secondary indexes with inclusive/exclusive range scans.
- Explainable index-range query planning with table-scan fallback.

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
from database_lab.storage import BufferPool, PageFile, PageTransaction, WriteAheadLog

with PageFile("data.db", 4096) as pages, WriteAheadLog("data.wal") as wal:
    pool = BufferPool(pages, capacity=32, wal=wal)
    with PageTransaction(wal, pool) as tx:
        tx.write_page(0, b"A" * pages.page_size)
    # Once all page transactions are complete, a checkpoint is safe:
    wal.checkpoint(pages)
```

If a process stops after the WAL commit record is durable but before a data-page write completes, call `recover(wal, pages)` on restart to redo committed page images. Uncommitted page images are ignored.

## Run tests

From the repository root:

```bash
python -m unittest discover -s database-lab/tests -v
```

## Correctness and concurrency boundaries

- Table rows must contain exactly the declared columns; primary keys cannot be null.
- The in-memory table engine publishes a candidate state under a table lock.
- WAL append and buffer-pool cache operations are serialized between threads in one process.
- PageTransaction holds the WAL lock across its page records, durable commit record and buffer writes.
- Checkpoint replays committed WAL images and fsyncs the data file before truncating the log. A crash before truncation is safe because redo is idempotent.
- Checkpoint callers must not have unlogged dirty frames waiting in a buffer pool.
- This does not provide multi-process locking, write-write conflict detection, serializable isolation, or full ACID.
- Secondary indexes remain in-memory and must be rebuilt after restart. Query planning is rule-based, not cost-based.
- Torn-page protection, page allocation/free lists and automated process-kill crash injection remain future work.

## Complexity

For a B-Tree with minimum degree *t*, search and insertion take O(log n) node visits. Table commit currently rebuilds the primary-key index, so commit is O(n log n).

Each milestone adds one explicit guarantee with focused tests. This repository is an educational implementation, not a production database.
