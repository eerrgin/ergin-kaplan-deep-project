import tempfile
import unittest
from pathlib import Path
from database_lab.storage import DoubleWritePageFile, PageFile, StorageEngine

class FinalStorageEngineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.root = Path(self.temp.name)
    def tearDown(self): self.temp.cleanup()
    def test_integrated_engine_allocates_writes_reopens_and_reuses_pages(self):
        with StorageEngine(self.root, page_size=128, buffer_capacity=2) as engine:
            page_id = engine.allocate_page(); self.assertEqual(page_id, 1)
            engine.write_page(page_id, b"a" * 128); self.assertEqual(engine.read_page(page_id), b"a" * 128)
            engine.free_page(page_id); reused = engine.allocate_page(); self.assertEqual(reused, page_id)
            self.assertEqual(engine.read_page(reused), bytes(128))
            engine.write_page(reused, b"b" * 128); self.assertEqual(engine.checkpoint(), 2)  # both committed page images are replayed
        with StorageEngine(self.root, page_size=128) as reopened:
            self.assertEqual(reopened.read_page(1), b"b" * 128)
            self.assertEqual(reopened.allocator.allocated_count, 1)
    def test_startup_replays_committed_wal_before_allocator_load(self):
        with StorageEngine(self.root, page_size=128) as engine:
            engine.wal.append_page("recovery-case", 4, b"r" * 128); engine.wal.commit("recovery-case")
        with StorageEngine(self.root, page_size=128) as recovered:
            self.assertEqual(recovered.replayed_pages, 1); self.assertEqual(recovered.read_page(4), b"r" * 128)
    def test_double_write_journal_repairs_interrupted_page_write(self):
        path = self.root / "data.pages"; journal = Path(str(path) + ".doublewrite"); payload = b"x" * 128
        with PageFile(path, 128): journal.write_bytes(DoubleWritePageFile._encode(3, payload))
        with PageFile(path, 128) as pages:
            protected = DoubleWritePageFile(pages)
            self.assertEqual(protected.read_page(3), payload); self.assertFalse(journal.exists()); protected.close()
    def test_double_write_rejects_corrupt_journal(self):
        path = self.root / "data.pages"; journal = Path(str(path) + ".doublewrite")
        journal.write_bytes(b"not-a-valid-page-image")
        with PageFile(path, 128) as pages:
            with self.assertRaises(ValueError): DoubleWritePageFile(pages)
if __name__ == "__main__": unittest.main()
