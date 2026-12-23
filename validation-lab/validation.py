"""Shared, dependency-free metrics for empirical model evaluation."""
from __future__ import annotations
import math
from collections import Counter
from typing import Iterable, Sequence


def _finite(values: Iterable[float], field: str) -> list[float]:
    result = [float(v) for v in values]
    if not result:
        raise ValueError(f"{field}: at least one observation is required")
    if not all(math.isfinite(v) for v in result):
        raise ValueError(f"{field}: values must be finite numbers")
    return result


def regression_metrics(actual: Sequence[float], predicted: Sequence[float]) -> dict:
    y = _finite(actual, "actual")
    p = _finite(predicted, "predicted")
    if len(y) != len(p):
        raise ValueError("actual and predicted lengths must match")
    errors = [guess - truth for truth, guess in zip(y, p)]
    mae = sum(abs(e) for e in errors) / len(errors)
    mse = sum(e * e for e in errors) / len(errors)
    mean = sum(y) / len(y)
    total = sum((v - mean) ** 2 for v in y)
    residual = sum(e * e for e in errors)
    r2 = None if total == 0 else 1 - residual / total
    return {"n": len(y), "mae": mae, "rmse": math.sqrt(mse),
            "bias": sum(errors) / len(errors), "r2": r2}


def classification_metrics(expected: Sequence[bool], detected: Sequence[bool]) -> dict:
    if not expected or len(expected) != len(detected):
        raise ValueError("expected and detected must be non-empty and equal length")
    tp = tn = fp = fn = 0
    for truth, guess in zip(expected, detected):
        if truth and guess: tp += 1
        elif not truth and not guess: tn += 1
        elif not truth and guess: fp += 1
        else: fn += 1
    div = lambda a, b: None if b == 0 else a / b
    precision = div(tp, tp + fp)
    recall = div(tp, tp + fn)
    specificity = div(tn, tn + fp)
    f1 = None if precision is None or recall is None or precision + recall == 0 else 2 * precision * recall / (precision + recall)
    n = tp + tn + fp + fn
    return {"n": n, "tp": tp, "tn": tn, "fp": fp, "fn": fn,
            "precision": precision, "recall": recall, "specificity": specificity,
            "f1": f1, "accuracy": (tp + tn) / n,
            "false_positive_rate": div(fp, fp + tn),
            "false_negative_rate": div(fn, fn + tp)}


def provenance_counts(labels: Iterable[str]) -> dict:
    counts = Counter(label.strip().lower() for label in labels)
    invalid = set(counts) - {"measured", "synthetic", "labelled"}
    if invalid:
        raise ValueError(f"unsupported provenance label(s): {', '.join(sorted(invalid))}")
    return dict(sorted(counts.items()))
