# Project B — Results

## Status
No NYC 311 dataset has been downloaded or profiled in this repository yet. Therefore there are no claimed counts, detection rates, false-alarm rates, throughput, or cost measurements.

Place the assignment's 2023 NYC 311 CSV at `data/nyc_311_2023.csv`, then run:
```bash
python scripts/run_project_b.py --input data/nyc_311_2023.csv
```

## Raw-data profile
Pending dataset run. The profiler writes observed column names, dtypes, null rates, duplicate counts, timestamp ranges, and examples to `outputs/project_b_profile.json`.

## Detector evaluation
| Corruption | Rules/schema | Statistical/ML | LLM review | Status |
|---|---:|---:|---:|---|
| 12 assignment corruption types | Not measured | Not measured | Not measured | Pending dataset + runs |

## Hybrid pipeline
Pending measured end-to-end run. The intended design applies cheap deterministic checks per row, statistical checks per batch, and LLM review only to selected flagged/sampled records.
