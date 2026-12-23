# Deep Project — Final Engineering Status

**Owner:** Ergin Kaplan  
**Status:** Completed educational engineering portfolio, within the documented boundaries below.

## Delivered laboratories

| Laboratory | Completed scope |
|---|---|
| Maze Quest Engine | Modular grid/maze model, pathfinding and graph exercises, gameplay state/mechanics, architecture notes and automated tests |
| Systems Lab | Bounded concurrency, back-pressure, worker lifecycle and failure-safe capacity behavior |
| Database Lab | B-Tree, relational in-memory transactions, optimistic conflict checks, secondary indexes, query planning, page storage, allocator, LRU buffer pool, WAL, redo recovery, checkpoints, double-write repair and integrated page-store facade |

## Final Database Lab integration

`StorageEngine` composes the low-level page components in a deliberate startup and durability sequence:

1. Recover a pending double-write sidecar image.
2. Replay committed WAL page images.
3. Load allocator metadata from the repaired/recovered page file.
4. Expose page allocation, page reads/writes, WAL-backed transactions and checkpoints.
5. During checkpoint, flush cached pages, replay committed log records, fsync the page file, then truncate the WAL.

The higher-level relational API remains an in-memory educational engine. The durable page store is a separate, integrated storage subsystem; the project does not claim a persistent SQL catalog or a fully ACID relational database.

## Verification

Run all database-lab tests from the repository root:

```bash
python -m unittest discover -s database-lab/tests -v
```

GitHub Actions provides repeatable checks for the Python laboratories. A green workflow is the release gate; a commit alone is not proof of passing tests.

## Known boundaries

- No multi-process locking or distributed transactions.
- Table-level optimistic conflict checks rather than row-level MVCC.
- Allocator metadata is not part of the WAL atomic commit protocol.
- Index snapshots require rebuild/coordination after table changes.
- Heuristic query planning, not a production cost model.
- No SQL parser, network protocol, replication, or production deployment claim.

The project is complete as an educational source repository with explicit guarantees, reproducible tests, documentation and a public portfolio entry. Future work may extend it, but is not required to understand or run the delivered scope.
