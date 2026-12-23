import tempfile
import unittest
from pathlib import Path

from database_lab.storage import BufferPool, BufferPoolFull, PageFile, WriteAheadLog, recover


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


if __name__ == "__main__":
    unittest.main()
