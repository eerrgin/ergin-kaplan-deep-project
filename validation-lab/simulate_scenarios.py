"""Generate deterministic, explicitly synthetic stress-test datasets.

These scenarios are engineering simulations, not observations or empirical evidence.
"""
from __future__ import annotations
import argparse
import csv
import json
import math
import random
from pathlib import Path

SEED = 20261223


def write_csv(path: Path, fields: list[str], records: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)


def regression_case(name: str, count: int, noise: float, bias: float = 0.0,
                    outlier_rate: float = 0.0, drift: float = 0.0,
                    heteroscedastic: bool = False) -> list[dict]:
    rng = random.Random(f"{SEED}:{name}")
    rows = []
    for i in range(count):
        actual = 8.0 + (i / max(1, count - 1)) * 42.0 + math.sin(i * 0.37) * 2.5
        local_noise = noise * (0.35 + (actual / 50.0) if heteroscedastic else 1.0)
        error = bias + drift * (i / max(1, count - 1)) + rng.gauss(0, local_noise)
        if rng.random() < outlier_rate:
            error += rng.choice([-1, 1]) * noise * 7
        rows.append({"sample_id": f"MF-{name}-{i+1:04d}",
                     "predicted": round(actual + error, 6),
                     "measured": round(actual, 6), "unit": "MPa",
                     "provenance": "synthetic"})
    return rows


def tiger_case(name: str, count: int, noise: float, bias: float = 0.0,
               drift: float = 0.0, shift: float = 0.0) -> list[dict]:
    records = []
    for seed in (11, 23, 47):
        rng = random.Random(f"{SEED}:{name}:{seed}")
        for i in range(count):
            split = "train" if i < int(count * 0.7) else ("validation" if i < int(count * 0.85) else "test")
            x = rng.uniform(-2, 2) + (shift if split == "test" else 0)
            actual = 0.65 * x + math.sin(x * 1.7) * 0.25 + 0.5
            error = bias + drift * (x / 2) + rng.gauss(0, noise)
            records.append({"dataset": name, "seed": seed, "split": split,
                            "sample_id": f"TK-{name}-{seed}-{i+1:05d}",
                            "actual": round(actual, 6), "predicted": round(actual + error, 6),
                            "provenance": "synthetic"})
    return records


def veil_case(name: str, positives: int, negatives: int, sensitivity: float,
              specificity: float) -> list[dict]:
    rng = random.Random(f"{SEED}:{name}")
    rows = []
    index = 0
    for truth, count, probability in ((True, positives, sensitivity),
                                      (False, negatives, 1 - specificity)):
        for _ in range(count):
            index += 1
            rows.append({"sample_id": f"VC-{name}-{index:05d}",
                         "expected": str(truth).lower(),
                         "detected": str(rng.random() < probability).lower(),
                         "provenance": "synthetic"})
    rng.shuffle(rows)
    return rows


def generate(output: Path) -> dict:
    output.mkdir(parents=True, exist_ok=True)
    manifest = {
        "title": "Synthetic scenario stress-test pack",
        "provenance": "synthetic",
        "seed": SEED,
        "warning": "All records are simulated; none are laboratory measurements or field observations.",
        "scenarios": []
    }

    mycel_cases = [
        ("nominal_low_noise", 120, 0.35, 0, 0, 0, False),
        ("measurement_noise", 120, 2.2, 0, 0, 0, False),
        ("systematic_positive_bias", 120, 0.55, 1.8, 0, 0, False),
        ("time_drift", 160, 0.65, 0, 3.0, 0, False),
        ("outlier_contamination", 160, 0.7, 0, 0, 0.06, False),
        ("heteroscedastic_noise", 160, 1.1, 0, 0, 0, True),
        ("small_sample", 12, 0.9, 0.3, 0, 0, False),
    ]
    for case in mycel_cases:
        name = case[0]
        path = f"mycelforge_{name}.csv"
        write_csv(output / path, ["sample_id", "predicted", "measured", "unit", "provenance"],
                  regression_case(*case))
        manifest["scenarios"].append({"project": "MycelForge", "scenario": name,
                                      "file": path, "rows": case[1],
                                      "stressors": name.replace("_", " ")})

    tiger_cases = [
        ("baseline_300", 300, 0.08, 0, 0, 0),
        ("larger_dataset_3000", 3000, 0.08, 0, 0, 0),
        ("high_noise", 600, 0.28, 0, 0, 0),
        ("systematic_bias", 600, 0.08, 0.12, 0, 0),
        ("concept_drift", 900, 0.08, 0, 0.22, 0),
        ("test_covariate_shift", 900, 0.08, 0, 0, 1.1),
    ]
    for case in tiger_cases:
        name = case[0]
        path = f"tigerk_{name}.csv"
        write_csv(output / path,
                  ["dataset", "seed", "split", "sample_id", "actual", "predicted", "provenance"],
                  tiger_case(*case))
        manifest["scenarios"].append({"project": "Tigerk", "scenario": name,
                                      "file": path, "rows": case[1] * 3,
                                      "stressors": name.replace("_", " ")})

    veil_cases = [
        ("balanced_reference", 500, 500, 0.94, 0.96),
        ("rare_positive_prevalence", 50, 1950, 0.94, 0.96),
        ("false_positive_stress", 500, 1500, 0.94, 0.82),
        ("false_negative_stress", 500, 1500, 0.72, 0.96),
        ("low_sensitivity", 300, 1700, 0.55, 0.97),
        ("high_false_alarm", 300, 1700, 0.97, 0.75),
    ]
    for case in veil_cases:
        name = case[0]
        path = f"veilcheck_{name}.csv"
        write_csv(output / path, ["sample_id", "expected", "detected", "provenance"],
                  veil_case(*case))
        manifest["scenarios"].append({"project": "VeilCheck", "scenario": name,
                                      "file": path, "rows": case[1] + case[2],
                                      "stressors": name.replace("_", " ")})

    (output / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default="data/simulated")
    args = parser.parse_args()
    manifest = generate(Path(args.output_dir))
    print(json.dumps({"generated_scenarios": len(manifest["scenarios"]),
                      "files": str(Path(args.output_dir)),
                      "provenance": "synthetic",
                      "warning": manifest["warning"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
