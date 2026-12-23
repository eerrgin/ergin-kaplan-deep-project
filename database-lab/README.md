# Database Lab — B-Tree & Transactions

**Author:** Ergin Kaplan  
**Area:** Database internals, indexing, relational data modeling and transaction boundaries.

This educational module builds a small in-memory relational engine from explicit primitives. It is designed for source-level study and automated verification, not as a production database.

## Implemented components

- **B-Tree map:** balanced multi-way search tree with split-on-insert, lookup and replacement.
- **Table schema:** declared columns and non-null primary-key validation.
- **Primary-key index:** B-Tree index for key-based lookup.
- **Transactions:** staged insert, upsert and delete operations.
- **Atomic publication:** commit builds a candidate table state and index before publishing them under a lock.
- **Rollback:** exceptions inside a transaction context discard staged changes.
- **Selection:** predicate-based row filtering.
- **Disk pages:** fixed-size binary pages with sparse zero-page reads and fsync.
- **Buffer pool:** bounded LRU cache, pin/unpin protection and dirty-page flushing.
- **WAL and recovery:** checksummed append-only log; redo of committed page images and skipping uncommitted updates.
- **Secondary indexes:** non-unique B-Tree-backed values and inclusive/exclusive range scans.
- **Query planner:** explainable index-range selection with table-scan fallback.

## Quick start

From the database-lab directory:

~~~python
from database_lab import Database

db = Database()
users = db.create_table("users", ("id", "name", "active"), "id")

with users.transaction() as tx:
    tx.insert({"id": 1, "name": "Ada", "active": True})
    tx.insert({"id": 2, "name": "Linus", "active": False})

print(users.get(1))
print(users.select(lambda row: row["active"]))
~~~

## Run tests

From the repository root:

~~~bash
python -m unittest discover -s tests -v
~~~

## Correctness and concurrency notes

- B-Tree minimum degree is at least two; keys must be mutually orderable.
- Duplicate B-Tree keys replace values without increasing tree size.
- Table rows must contain exactly the declared columns.
- Primary keys cannot be null and must be unique.
- Transaction writes are private until commit.
- Commit publishes a fully constructed candidate state under a re-entrant lock.
- Readers take the same lock while capturing a consistent table snapshot.
- This is single-process, in-memory atomicity. It is not crash-safe durability, full ACID, serializable isolation, or multi-process coordination.

## Complexity

For a B-Tree with minimum degree *t*, search and insertion take O(log n) node visits; each node contains at most 2t−1 keys. This implementation uses binary search within each node. Table commit currently rebuilds the primary-key index, so commit is O(n log n) rather than incremental.

## Next engineering milestones

1. Fixed-size pages and a page cache.
2. Append-only write-ahead log (WAL) and crash recovery.
3. Buffer pool and page eviction.
4. Secondary indexes and range scans.
5. Query planner and execution operators.
6. Isolation levels and concurrent transaction conflict detection.

## Storage layer quick start

~~~python
from database_lab.storage import PageFile, BufferPool, WriteAheadLog

with PageFile("data.db", page_size=4096) as pages, WriteAheadLog("data.wal") as wal:
    pool = BufferPool(pages, capacity=32, wal=wal)
    page = b"A" * pages.page_size
    wal.append_page("tx-1", 0, page)
    wal.commit("tx-1")
    pool.write_page(0, page)
    pool.flush_all()
~~~

Run all database-lab tests from the repository root:

~~~bash
python -m unittest discover -s database-lab/tests -v
~~~

**Durability contract:** page images are logged before commit; the commit record is fsynced. Buffer-pool dirty-page writes call WAL.flush() first. Recovery replays only committed page images. Applications must log and commit a page image before asking the buffer pool to flush that page.

**Scope:** this is a teaching implementation, not a production database. It does not yet implement page allocation/free lists, concurrent WAL writers, checkpoints, log truncation, transaction isolation, or torn-page protection. Secondary indexes are in-memory and must be rebuilt after restart. The query planner is deliberately small and does not estimate costs.

The limitations are deliberate: each milestone should add one verifiable storage-engine guarantee at a time.
