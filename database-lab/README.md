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

## Quick start

From the repository root:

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
python -m unittest discover -s database-lab/tests -v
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

The limitations are deliberate: each milestone should add one verifiable storage-engine guarantee at a time.
