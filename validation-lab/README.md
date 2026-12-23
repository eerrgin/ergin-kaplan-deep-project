# Empirical Validation & Benchmark Lab

A reproducible evaluation workspace connecting three independent projects:
- **MycelForge** — compare model estimates with measured laboratory outcomes.
- **Tigerk** — run repeatable experiments over larger tabular datasets and multiple seeds.
- **VeilCheck** — quantify detection quality, false positives and false negatives.

This suite does not claim that synthetic examples are laboratory evidence. Every record carries a provenance label; only measured records may be used to support empirical claims.

## Quick start
Python 3.10+, standard library only:

```bash
cd validation-lab
python -m unittest discover -s tests -v
python run_validation.py mycel data/mycelforge_example.csv
python run_validation.py tigerk data/tigerk_predictions_example.csv
python run_validation.py veilcheck data/veilcheck_example.csv
```

Each command prints machine-readable JSON. Redirect it to a file to retain an experiment result:
```bash
python run_validation.py mycel data/mycelforge_example.csv > mycel-report.json
```

## Input contracts

**MycelForge CSV:** `sample_id,predicted,measured,unit,provenance`. One row per specimen/property pair. Use a consistent unit and property within a file. `provenance` is `measured` or `synthetic`.

**Tigerk CSV:** `dataset,seed,split,sample_id,actual,predicted,provenance`. Use `split=test` for reported generalization metrics. Grouped summaries are emitted per dataset and seed.

**VeilCheck CSV:** `sample_id,expected,detected,provenance`. Boolean values accept true/false, 1/0, yes/no. Positive means the labelled issue is present and the detector flagged it.

## Metrics
Regression: MAE, RMSE, mean error (bias), R² and sample count. Classification: TP, TN, FP, FN, precision, recall, specificity, F1, accuracy, false-positive rate and false-negative rate. Undefined denominators are represented as JSON null, never silently converted to zero.

## Scientific and operational safeguards
- No fabricated lab measurements or performance claims.
- Synthetic fixtures are explicitly marked and are only smoke-test data.
- Empty, malformed, non-finite and inconsistent records fail with actionable errors.
- Tigerk test split is evaluated separately from training/validation rows.
- Reports include input counts and provenance counts.
- This is an evaluation harness, not a certification or substitute for domain-specific protocols.

## Connected projects
- [MycelForge](https://github.com/eerrgin/mycelforge)
- [Tigerk](https://github.com/eerrgin/Tigerk)
- [VeilCheck](https://github.com/eerrgin/VeilCheck)
