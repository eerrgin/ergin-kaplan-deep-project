import tempfile
import threading
import unittest
from pathlib import Path

from database_lab.storage import (
    BufferPool, BufferPoolFull, DoubleWritePageFile, PageAllocator, PageFile,
    PageTransaction, WriteAheadLog, recover,
)


class StorageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_fixed_size_page_round_trip_and_sparse_zero_page(self):
        with PageFile(self.root / "data.db", page_size=128) as pages:
            self.assertEqual(pages.read_page(3), bytes(128))
            payload = b"x" * 128
            pages.write_page(3, payload)
            pages.flush()
            self.assertEqual(pages.read_page(3), payload)
            self.assertEqual(pages.page_count, 4)

    def test_rejects_invalid_page_sizes_and_payloads(self):
        with self.assertRaises(ValueError):
            PageFile(self.root / "bad.db", page_size=12)
        with PageFile(self.root / "data.db", page_size=128) as pages:
            with self.assertRaises(ValueError):
                pages.write_page(0, b"short")

    def test_lru_eviction_flushes_dirty_page(self):
        with PageFile(self.root / "data.db", page_size=128) as pages:
            pool = BufferPool(pages, capacity=1)
            pool.write_page(0, b"a" * 128)
            pool.read_page(1)
            self.assertEqual(pages.read_page(0), b"a" * 128)
            self.assertEqual(len(pool), 1)

    def test_pinned_frames_cannot_be_evicted(self):
        with PageFile(self.root / "data.db", page_size=128) as pages:
            pool = BufferPool(pages, capacity=1)
            pool.pin(0)
            with self.assertRaises(BufferPoolFull):
                pool.read_page(1)
            pool.unpin(0)
            self.assertEqual(pool.read_page(1), bytes(128))

    def test_wal_replays_committed_pages_and_skips_uncommitted(self):
        with PageFile(self.root / "data.db", page_size=128) as pages:
            with WriteAheadLog(self.root / "data.wal") as wal:
                wal.append_page("tx-1", 0, b"a" * 128)
                wal.commit("tx-1")
                wal.append_page("tx-2", 1, b"b" * 128)
                self.assertEqual(recover(wal, pages), 1)
            self.assertEqual(pages.read_page(0), b"a" * 128)
            self.assertEqual(pages.read_page(1), bytes(128))

    def test_wal_ignores_corrupt_tail(self):
        path = self.root / "data.wal"
        with WriteAheadLog(path) as wal:
            wal.append_page("tx-1", 0, b"c" * 128)
            wal.commit("tx-1")
        with path.open("ab") as target:
            target.write(b'{"partial":')
        with WriteAheadLog(path) as wal, PageFile(self.root / "data.db", 128) as pages:
            self.assertEqual(recover(wal, pages), 1)
            self.assertEqual(pages.read_page(0), b"c" * 128)

    def test_page_transaction_commits_through_wal(self):
        with PageFile(self.root / "data.db", 128) as pages, WriteAheadLog(self.root / "data.wal") as wal:
            pool = BufferPool(pages, capacity=2, wal=wal)
            with PageTransaction(wal, pool, "atomic-1") as tx:
                tx.write_page(0, b"z" * 128)
                tx.write_page(1, b"y" * 128)
            self.assertEqual(pages.read_page(0), b"z" * 128)
            self.assertEqual(pages.read_page(1), b"y" * 128)
            self.assertEqual(recover(wal, pages), 2)

    def test_page_transaction_rollback_writes_nothing(self):
        with PageFile(self.root / "data.db", 128) as pages, WriteAheadLog(self.root / "data.wal") as wal:
            pool = BufferPool(pages, capacity=2, wal=wal)
            tx = PageTransaction(wal, pool, "rollback-1")
            tx.write_page(0, b"q" * 128)
            tx.rollback()
            self.assertEqual(pages.read_page(0), bytes(128))
            self.assertEqual(list(wal.records()), [])

    def test_wal_serializes_concurrent_appends(self):
        path = self.root / "concurrent.wal"
        with WriteAheadLog(path) as wal:
            threads = [
                threading.Thread(target=lambda n=n: wal.append_page(f"tx-{n}", n, bytes(128)))
                for n in range(24)
            ]
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join()
            lsns = [record["lsn"] for record in wal.records()]
            self.assertEqual(len(lsns), 24)
            self.assertEqual(lsns, list(range(1, 25)))

    def test_buffer_pool_serializes_concurrent_page_access(self):
        with PageFile(self.root / "data.db", 128) as pages:
            pool = BufferPool(pages, capacity=8)
            failures = []
            def worker(page_id):
                try:
                    pool.write_page(page_id, bytes([page_id]) * 128)
                    pool.read_page(page_id)
                except Exception as error:
                    failures.append(error)
            threads = [threading.Thread(target=worker, args=(n,)) for n in range(8)]
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join()
            pool.flush_all()
            self.assertEqual(failures, [])
            for page_id in range(8):
                self.assertEqual(pages.read_page(page_id), bytes([page_id]) * 128)

    def test_checkpoint_persists_committed_pages_then_truncates_log(self):
        wal_path = self.root / "checkpoint.wal"
        with PageFile(self.root / "data.db", 128) as pages, WriteAheadLog(wal_path) as wal:
            wal.append_page("tx-checkpoint", 2, b"k" * 128)
            wal.commit("tx-checkpoint")
            self.assertEqual(wal.checkpoint(pages), 1)
            self.assertEqual(list(wal.records()), [])
            self.assertEqual(pages.read_page(2), b"k" * 128)
            wal.append_page("tx-after", 3, b"m" * 128)
            wal.commit("tx-after")
            self.assertEqual([r["lsn"] for r in wal.records()], [1, 2])

    def test_checkpoint_keeps_uncommitted_page_out_of_data_file(self):
        with PageFile(self.root / "data.db", 128) as pages, WriteAheadLog(self.root / "data.wal") as wal:
            wal.append_page("tx-open", 0, b"u" * 128)
            self.assertEqual(wal.checkpoint(pages), 0)
            self.assertEqual(pages.read_page(0), bytes(128))
            self.assertEqual(list(wal.records()), [])

    def test_page_allocator_reuses_freed_pages_and_survives_reopen(self):
        path = self.root / "allocator.db"
        with PageFile(path, 128) as pages:
            allocator = PageAllocator(pages)
            first = allocator.allocate()
            second = allocator.allocate()
            self.assertEqual((first, second), (1, 2))
            allocator.free(first)
            self.assertEqual(allocator.free_count, 1)
        with PageFile(path, 128) as pages:
            allocator = PageAllocator(pages)
            self.assertEqual(allocator.allocated_count, 1)
            self.assertEqual(allocator.allocate(), 1)
            self.assertEqual(allocator.free_count, 0)

    def test_allocator_rejects_double_free_and_metadata_page(self):
        with PageFile(self.root / "allocator.db", 128) as pages:
            allocator = PageAllocator(pages)
            page_id = allocator.allocate()
            allocator.free(page_id)
            with self.assertRaises(ValueError):
                allocator.free(page_id)
            with self.assertRaises(ValueError):
                allocator.free(0)

    def test_double_write_replays_durable_journal_after_simulated_crash(self):
        data_path = self.root / "doublewrite.db"
        journal_path = self.root / "doublewrite.journal"
        payload = b"r" * 128
        with PageFile(data_path, 128) as pages:
            wrapper = DoubleWritePageFile(pages, journal_path)
            journal_path.write_bytes(wrapper._encode(4, payload))
            # Simulate a crash after the journal fsync but before the data write.
        with PageFile(data_path, 128) as pages:
            wrapper = DoubleWritePageFile(pages, journal_path)
            self.assertEqual(wrapper.read_page(4), payload)
            self.assertFalse(journal_path.exists())

    def test_double_write_rejects_corrupt_journal(self):
        with PageFile(self.root / "data.db", 128) as pages:
            journal = self.root / "bad.journal"
            journal.write_bytes(b"not-json")
            with self.assertRaises(ValueError):
                DoubleWritePageFile(pages, journal)


if __name__ == "__main__":
    unittest.main()
