"""Run Tigerk's own Ag network on a numeric CSV across repeatable seeds.

Target values must lie in [0, 1], matching Tigerk's sigmoid output. Features are
min-max scaled using training rows only. Output rows are test-only predictions.
"""
from __future__ import annotations
import argparse
import csv
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from validation import regression_metrics


def load_dataset(path: str, target: str):
    with open(path, newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames or target not in reader.fieldnames:
            raise ValueError(f"CSV must include target column {target!r}")
        features = [c for c in reader.fieldnames if c != target]
        if not features: raise ValueError("at least one feature column is required")
        records = []
        for row in reader:
            x = [float(row[c]) for c in features]
            y = float(row[target])
            if not all(map(lambda v: __import__("math").isfinite(v), x + [y])):
                raise ValueError("dataset values must be finite")
            if not 0 <= y <= 1: raise ValueError("target values must be in [0, 1] for sigmoid output")
            records.append((x, y))
    if len(records) < 10: raise ValueError("at least 10 rows are required for a train/test experiment")
    return features, records


def scale_fit(train, test):
    width = len(train[0][0])
    mins = [min(row[0][i] for row in train) for i in range(width)]
    maxs = [max(row[0][i] for row in train) for i in range(width)]
    def apply(row):
        return [0.0 if maxs[i] == mins[i] else (row[0][i] - mins[i]) / (maxs[i] - mins[i]) for i in range(width)]
    return [(apply(row), row[1]) for row in train], [(apply(row), row[1]) for row in test]


def run(tigerk_dir: str, csv_path: str, target: str, seeds: list[int], epochs: int, test_fraction: float):
    sys.path.insert(0, str(Path(tigerk_dir).resolve()))
    from ag import Ag
    features, records = load_dataset(csv_path, target)
    outputs = []
    for seed in seeds:
        shuffled = records[:]
        random.Random(seed).shuffle(shuffled)
        cut = max(1, min(len(shuffled)-1, int(len(shuffled) * (1-test_fraction))))
        train, test = scale_fit(shuffled[:cut], shuffled[cut:])
        net = Ag(len(features), [8, 4, 1], tohum=seed)
        net.egit([([*x], [y]) for x, y in train], tur_sayisi=epochs, oran=0.15, rapor=0)
        actual = [y for _, y in test]
        predicted = [net.tahmin(x)[0] for x, _ in test]
        outputs.append({"seed": seed, "train_n": len(train), "test_n": len(test),
                        "metrics": regression_metrics(actual, predicted)})
    return {"project": "Tigerk", "dataset": Path(csv_path).name, "features": features,
            "target": target, "epochs": epochs, "test_fraction": test_fraction,
            "runs": outputs, "provenance": "user-supplied dataset; declare source and license separately"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tigerk-dir", required=True, help="Path to a local clone of eerrgin/Tigerk")
    parser.add_argument("--csv", required=True)
    parser.add_argument("--target", required=True)
    parser.add_argument("--seeds", default="11,23,37")
    parser.add_argument("--epochs", type=int, default=300)
    parser.add_argument("--test-fraction", type=float, default=0.2)
    args = parser.parse_args()
    if args.epochs < 1 or not 0 < args.test_fraction < 1: parser.error("epochs must be positive and test-fraction between 0 and 1")
    result = run(args.tigerk_dir, args.csv, args.target, [int(x) for x in args.seeds.split(",")], args.epochs, args.test_fraction)
    print(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False))


if __name__ == "__main__":
    main()
