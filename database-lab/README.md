# Database Lab — B-Tree, Transactions & Durable Storage

**Author:** Ergin Kaplan  
**Area:** Database internals, indexing, transaction boundaries, storage engineering and recovery.

This educational module builds a small relational engine and a separately integrated durable page store from explicit primitives. It is designed for source-level study and automated verification—not as a production database or a replacement for SQLite/PostgreSQL.

## Completed technical scope

### Relational and query layer
- B-Tree map, table schemas, primary-key index and staged in-memory transactions.
- Stable snapshot reads and optimistic table-version validation; stale commits raise `TransactionConflict`.
- Non-unique secondary B-Tree index with exact and inclusive/exclusive range scans.
- Versioned, SHA-256-verified secondary-index snapshots with atomic file publication and rebuild-from-table support.
- Cost-aware query planning that compares estimated index lookup work with table-scan work.

### Durable storage layer
- Fixed-size page files, sparse zero-page reads and explicit fsync.
- Persistent page allocator with reserved metadata page, free-list reuse and reopen support.
- Bounded LRU buffer pool with pin/unpin protection, dirty-page flush and safe cache invalidation.
- Checksummed append-only WAL, durable commit records and redo recovery of committed full-page images.
- WAL-backed page transactions and checkpoint ordering: replay, fsync data, then truncate the log.
- Checksummed double-write sidecar that repairs an interrupted/torn page write during startup.
- Integrated `StorageEngine` facade composing double-write recovery, WAL redo, allocator, buffer pool, transactions and checkpointing.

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

## Integrated durable page store

```python
from database_lab.storage import StorageEngine
with StorageEngine("./var/database", page_size=4096, buffer_capacity=32) as store:
    page_id = store.allocate_page()
    store.write_page(page_id, b"A" * 4096)
    assert store.read_page(page_id) == b"A" * 4096
    store.checkpoint()
```

The store creates `data.pages`, `data.wal`, and a transient `data.pages.doublewrite` journal. Startup repairs a surviving double-write record, replays committed WAL page images, and only then loads allocator metadata. Page zero is reserved for allocator metadata; allocated data pages begin at one.

## Persistent secondary index

```python
from database_lab import Database
from database_lab.secondary_index import SecondaryIndex
db = Database()
people = db.create_table("people", ("id", "age"), "id")
with people.transaction() as tx:
    tx.insert({"id": 1, "age": 34})
    tx.insert({"id": 2, "age": 34})
index = SecondaryIndex.rebuild(people, "age", "./var/age.idx")
restored = SecondaryIndex.load("./var/age.idx")
assert restored.exact(34) == {1, 2}
```

Index snapshots are versioned, checksummed and atomically published. They are not transactionally coupled to commits in the in-memory relational table; rebuild them after table changes or coordinate publication at the application layer.

## Run tests

From the repository root:

```bash
python -m unittest discover -s database-lab/tests -v
```

## Guarantees and explicit boundaries

- Relational `Database`/`Table` objects are in-memory. `StorageEngine` is a durable page store; a durable SQL/catalog/row serialization layer connecting the relational API to page layouts is not claimed.
- Relational optimistic conflict detection is table-granular, not row-level MVCC. Concurrent writes to separate rows of the same table may conflict.
- WAL, buffer-pool and double-write synchronization are process-local. Multi-process file locks and concurrent multi-writer recovery are not implemented.
- The double-write implementation uses one sidecar slot and assumes a single writer per file.
- Page allocation metadata is persisted directly and is not transactionally coordinated with WAL page transactions.
- Secondary-index snapshots are not part of an atomic commit with table rows.
- The query planner uses transparent heuristic estimates, not production histograms or adaptive statistics.
- No SQL parser, network server, replication, distributed consensus, encryption-at-rest or production-grade ACID certification is claimed.

These are deliberate educational boundaries, not hidden promises. The project is complete as a documented, tested engineering laboratory within this stated scope.

## Complexity notes

For a B-Tree with minimum degree *t*, search and insertion take O(log n) node visits. Table commit currently rebuilds its primary-key index, so commit is O(n log n). Query-plan estimates are educational heuristics and should be compared with measurements before optimization claims are made.
