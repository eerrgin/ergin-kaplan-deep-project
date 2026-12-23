import math
import tempfile
import unittest
from pathlib import Path
from validation import regression_metrics, classification_metrics, provenance_counts
from run_validation import mycel, tigerk, veilcheck


class MetricsTests(unittest.TestCase):
    def test_regression_known_values(self):
        result = regression_metrics([1, 2, 3], [2, 2, 4])
        self.assertAlmostEqual(result["mae"], 2 / 3)
        self.assertAlmostEqual(result["rmse"], math.sqrt(2 / 3))
        self.assertAlmostEqual(result["bias"], 2 / 3)

    def test_constant_target_has_undefined_r2(self):
        self.assertIsNone(regression_metrics([2, 2], [2, 3])["r2"])

    def test_rejects_nan_and_length_mismatch(self):
        with self.assertRaises(ValueError): regression_metrics([1], [float("nan")])
        with self.assertRaises(ValueError): regression_metrics([1, 2], [1])

    def test_confusion_matrix_and_rates(self):
        result = classification_metrics([1, 1, 0, 0], [1, 0, 1, 0])
        self.assertEqual((result["tp"], result["tn"], result["fp"], result["fn"]), (1, 1, 1, 1))
        self.assertEqual(result["false_positive_rate"], 0.5)
        self.assertEqual(result["false_negative_rate"], 0.5)
        self.assertEqual(result["f1"], 0.5)

    def test_undefined_precision(self):
        self.assertIsNone(classification_metrics([False], [False])["precision"])

    def test_provenance_is_explicit(self):
        self.assertEqual(provenance_counts(["synthetic", "measured", "labelled"]), {"labelled": 1, "measured": 1, "synthetic": 1})
        with self.assertRaises(ValueError): provenance_counts(["unknown"])

    def test_mycel_groups_properties_without_mixing_units(self):
        import csv
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "mycel.csv"
            with path.open("w", newline="", encoding="utf-8") as stream:
                writer = csv.DictWriter(stream, fieldnames=["sample_id", "property", "predicted", "measured", "unit", "provenance"])
                writer.writeheader()
                writer.writerow({"sample_id":"a","property":"compressiveMPa","predicted":"0.4","measured":"0.5","unit":"MPa","provenance":"measured"})
                writer.writerow({"sample_id":"a","property":"densityKgM3","predicted":"300","measured":"310","unit":"kg/m3","provenance":"measured"})
            result = mycel(str(path))
            self.assertEqual(set(result["metrics_by_property"]), {"compressiveMPa", "densityKgM3"})
            self.assertIsNone(result["metrics"])

    def test_all_example_workflows(self):
        root = Path(__file__).parents[1] / "data"
        self.assertEqual(mycel(str(root / "mycelforge_example.csv"))["evidence_status"], "synthetic-only")
        self.assertEqual(len(tigerk(str(root / "tigerk_predictions_example.csv"))["test_groups"]), 2)
        result = veilcheck(str(root / "veilcheck_example.csv"))["metrics"]
        self.assertEqual((result["fp"], result["fn"]), (1, 1))


if __name__ == "__main__":
    unittest.main()
