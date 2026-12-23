# Empirical Validation & Benchmark Lab

A reproducible evaluation workspace connecting three independent projects:
- **MycelForge** — compare model estimates with measured laboratory outcomes.
- **Tigerk** — run repeatable experiments over larger tabular datasets and multiple seeds.
- **VeilCheck** — quantify detection quality, false positives and false negatives.

The lab separates measured evidence from controlled simulation. Generated scenarios are **synthetic stress tests**, not real laboratory measurements, production observations, or proof of model performance. Every generated row is labelled `synthetic`; do not present it as measured evidence.

## Quick start
Python 3.10+, standard library only:

```bash
cd validation-lab
python -m unittest discover -s tests -v
python run_validation.py mycel data/mycelforge_example.csv
python run_validation.py tigerk data/tigerk_predictions_example.csv
python run_validation.py veilcheck data/veilcheck_example.csv
```

## Scenario simulation pack

Generate a deterministic suite of 19 stress scenarios (fixed seed, reproducible CSV files and a manifest):

```bash
python simulate_scenarios.py --output-dir data/simulated
```

Then evaluate the generated files through the same metric pipeline:

```bash
for f in data/simulated/mycelforge_*.csv; do python run_validation.py mycel "$f"; done
for f in data/simulated/tigerk_*.csv; do python run_validation.py tigerk "$f"; done
for f in data/simulated/veilcheck_*.csv; do python run_validation.py veilcheck "$f"; done
```

### Included scenarios

| Project | Stress scenarios |
|---|---|
| MycelForge | nominal low noise, measurement noise, systematic positive bias, time drift, outlier contamination, heteroscedastic noise, small sample |
| Tigerk | 300-row baseline, 3,000-row larger dataset, high noise, systematic bias, concept drift, test covariate shift; each uses three seeds |
| VeilCheck | balanced reference, rare-positive prevalence, false-positive stress, false-negative stress, low sensitivity, high false-alarm rate |

The scenario manifest records each file, row count, project, and stressor. The fixed random seed makes generated files repeatable. These scenarios help exercise metric calculations and expose failure modes; they do **not** estimate real-world prevalence, accuracy, or expected outcomes.

## Input contracts

**MycelForge CSV:** `sample_id,predicted,measured,unit,provenance`. One row per specimen/property pair. Use a consistent unit and property within a file. `provenance` is `measured` or `synthetic`.

**Tigerk CSV:** `dataset,seed,split,sample_id,actual,predicted,provenance`. Use `split=test` for reported generalization metrics. Grouped summaries are emitted per dataset and seed.

**VeilCheck CSV:** `sample_id,expected,detected,provenance`. Boolean values accept true/false, 1/0, yes/no. Positive means the labelled issue is present and the detector flagged it.

## Metrics

Regression: MAE, RMSE, mean error (bias), R² and sample count. Classification: TP, TN, FP, FN, precision, recall, specificity, F1, accuracy, false-positive rate and false-negative rate. Undefined denominators are represented as JSON null, never silently converted to zero.

## Scientific and operational safeguards

- No fabricated lab measurements or performance claims.
- Simulated records are explicitly marked `synthetic` and isolated from empirical evidence.
- Empty, malformed, non-finite and inconsistent records fail with actionable errors.
- Tigerk test split is evaluated separately from training/validation rows.
- Reports include input counts and provenance counts.
- This is an evaluation harness, not a certification or substitute for domain-specific protocols.
- For real claims, replace or supplement the synthetic CSVs with traceable laboratory/field exports, retain sample IDs and units, and document collection protocol, exclusions, calibration, and split strategy.

## Connected projects

- [MycelForge](https://github.com/eerrgin/mycelforge)
- [Tigerk](https://github.com/eerrgin/Tigerk)
- [VeilCheck](https://github.com/eerrgin/VeilCheck)
