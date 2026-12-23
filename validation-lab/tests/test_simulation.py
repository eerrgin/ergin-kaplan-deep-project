import json
import tempfile
import unittest
from pathlib import Path
from simulate_scenarios import generate


class ScenarioSimulationTests(unittest.TestCase):
    def test_generates_expected_scenarios_and_explicit_provenance(self):
        with tempfile.TemporaryDirectory() as directory:
            manifest = generate(Path(directory))
            self.assertEqual(len(manifest["scenarios"]), 19)
            self.assertEqual(manifest["provenance"], "synthetic")
            for item in manifest["scenarios"]:
                path = Path(directory) / item["file"]
                self.assertTrue(path.exists())
                content = path.read_text(encoding="utf-8")
                self.assertIn("synthetic", content)
            self.assertTrue((Path(directory) / "manifest.json").exists())

    def test_generation_is_reproducible(self):
        with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
            generate(Path(first))
            generate(Path(second))
            first_files = sorted(p.name for p in Path(first).glob("*.csv"))
            second_files = sorted(p.name for p in Path(second).glob("*.csv"))
            self.assertEqual(first_files, second_files)
            for name in first_files:
                self.assertEqual((Path(first) / name).read_bytes(),
                                 (Path(second) / name).read_bytes())


if __name__ == "__main__":
    unittest.main()
