"""CLI entry point for MycelForge, Tigerk and VeilCheck evaluation exports."""
from __future__ import annotations
import csv
import json
import math
import sys
from collections import defaultdict
from pathlib import Path
from validation import regression_metrics, classification_metrics, provenance_counts


def rows(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8-sig") as stream:
        data = list(csv.DictReader(stream))
    if not data:
        raise ValueError("CSV has no data rows")
    return data


def number(row: dict, key: str) -> float:
    value = float(row[key])
    if not math.isfinite(value):
        raise ValueError(f"{key} must be finite")
    return value


def boolean(value: str) -> bool:
    normalized = value.strip().lower()
    if normalized in {"true", "1", "yes", "y"}: return True
    if normalized in {"false", "0", "no", "n"}: return False
    raise ValueError(f"invalid boolean value: {value!r}")


def require(row: dict, fields: set[str]) -> None:
    missing = fields - set(row)
    if missing: raise ValueError(f"missing CSV columns: {', '.join(sorted(missing))}")


def mycel(path: str) -> dict:
    data = rows(path)
    require(data[0], {"sample_id", "predicted", "measured", "unit", "provenance"})
    groups = defaultdict(list)
    for row in data:
        prop = row.get("property", "unspecified").strip() or "unspecified"
        unit = row["unit"].strip()
        if not unit:
            raise ValueError("MycelForge rows require a non-empty unit")
        groups[(prop, unit)].append(row)
    metrics_by_property = {}
    for (prop, unit), group in sorted(groups.items()):
        metrics_by_property[prop] = {
            "unit": unit,
            "metrics": regression_metrics([number(r, "measured") for r in group],
                                          [number(r, "predicted") for r in group]),
        }
    labels = [r["provenance"] for r in data]
    provenance = provenance_counts(labels)
    return {"project": "MycelForge", "metrics_by_property": metrics_by_property,
            "metrics": next(iter(metrics_by_property.values()))["metrics"] if len(metrics_by_property) == 1 else None,
            "provenance": provenance,
            "evidence_status": "measured-data-present" if "measured" in provenance else "synthetic-only"}


def tigerk(path: str) -> dict:
    data = rows(path)
    require(data[0], {"dataset", "seed", "split", "sample_id", "actual", "predicted", "provenance"})
    groups = defaultdict(list)
    for row in data:
        if row["split"].strip().lower() == "test":
            groups[(row["dataset"], row["seed"])].append(row)
    if not groups: raise ValueError("Tigerk report requires at least one split=test row")
    results = []
    for (dataset, seed), group in sorted(groups.items()):
        results.append({"dataset": dataset, "seed": seed,
                        "metrics": regression_metrics([number(r, "actual") for r in group],
                                                      [number(r, "predicted") for r in group])})
    labels = [r["provenance"] for r in data]
    return {"project": "Tigerk", "test_groups": results,
            "provenance": provenance_counts(labels),
            "note": "Only test-split rows contribute to reported metrics."}


def veilcheck(path: str) -> dict:
    data = rows(path)
    require(data[0], {"sample_id", "expected", "detected", "provenance"})
    labels = [r["provenance"] for r in data]
    return {"project": "VeilCheck",
            "metrics": classification_metrics([boolean(r["expected"]) for r in data],
                                              [boolean(r["detected"]) for r in data]),
            "provenance": provenance_counts(labels),
            "evidence_status": "labelled-evaluation-set"}


def main(argv: list[str]) -> int:
    if len(argv) != 3 or argv[1] not in {"mycel", "tigerk", "veilcheck"}:
        print("Usage: python run_validation.py {mycel|tigerk|veilcheck} data.csv", file=sys.stderr)
        return 2
    try:
        result = {"mycel": mycel, "tigerk": tigerk, "veilcheck": veilcheck}[argv[1]](argv[2])
        print(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"validation error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
