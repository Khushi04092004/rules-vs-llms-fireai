# Rules vs LLMs — Fire AI Take-Home

A reproducible research project comparing deterministic rules, query-time LLM reasoning, and LLM-compiled rules for Indian salary-tax calculations, alongside rule/statistical/LLM data-quality checks on NYC 311 service requests.

> **Current status:** The deterministic test suite and reproducible NYC 311 sample benchmark pass on GitHub Actions. The Gemini-assisted NYC 311 evaluation has also completed successfully on a 10,000-record calendar-year 2023 sample using `gemini-2.5-flash`. Results and limitations are reported separately; the sample is chronological rather than random or statistically representative.

## Project scope

- **Project A — Indian salary-tax rules vs LLMs:** salary-only tax computation for FY 2024-25 (AY 2025-26) and FY 2025-26 (AY 2026-27), with explicit input validation, calculation traces, tests, and Gemini adapters.
- **Project B — NYC 311 data quality:** dataset profiling, controlled corruption injection, deterministic and statistical detectors, optional Gemini review, and hybrid orchestration.
- Reports distinguish measured outputs from unrun experiments and validation still required.

## Quick start

Python 3.10+ recommended.

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\\Scripts\\activate
pip install -e ".[dev]"
cp .env.example .env        # optional; add GEMINI_API_KEY locally
python -m pytest
python scripts/run_all.py
```

No API key is needed for deterministic tests. Gemini-backed paths require `GEMINI_API_KEY`; do not commit `.env` or expose the key in source code.

## Project B: NYC 311 data and evaluation

The project uses NYC Open Data dataset `erm2-nwe9`. Download the calendar-year 2023 extract with:

```bash
python scripts/download_nyc_311.py
python scripts/profile_nyc_311.py --input data/nyc_311_2023.csv
python scripts/run_project_b.py --input data/nyc_311_2023.csv
```

The dataset is not committed. The GitHub Actions evaluation uses a reproducible **earliest-chronological sample of 10,000 records**, ordered by creation date and unique key.

### Measured Gemini evaluation

The [Gemini NYC 311 evaluation workflow](https://github.com/Khushi04092004/rules-vs-llms-fireai/actions/workflows/gemini-nyc311-evaluation.yml) completed successfully on 18 December 2026.

- [Successful workflow run and logs](https://github.com/Khushi04092004/rules-vs-llms-fireai/actions/runs/50356313903)
- [Download Gemini evaluation JSON artifact](https://github.com/Khushi04092004/rules-vs-llms-fireai/actions/runs/50356313903/artifacts/17253687496)
- Model configured: `gemini-2.5-flash`
- Input: 10,000 chronological NYC 311 records, 44 columns
- Profile checks: 0 exact duplicate rows; 0 unparseable created dates; 0 unparseable closed dates; 0 closed-before-created cases; 0 latitude or longitude range violations.
- Deterministic rule detector output: 751 findings (374 resolution/status contradictions, 196 complaint/descriptor mismatches, 179 possible PII matches, and 2 ZIP/borough mismatches).
- Statistical detector output: 7,560 findings/candidates (7,381 possible near-duplicate candidates, 161 agency-level null spikes, 11 high-null-rate columns, and 7 numeric-tail outliers).
- Gemini review status: completed; 4 records were flagged as two possible near-duplicate pairs. These are **review candidates**, not confirmed duplicate records or ground-truth errors.

The counts above are raw detector outputs, not accuracy scores. Overlapping findings may refer to the same record or underlying issue. No precision, recall, F1, false-positive rate, or false-negative rate is claimed because this sample does not have independently labelled ground truth. Gemini review was limited to the candidate records passed to the LLM by the pipeline; it is not a full manual review of all 10,000 records.

The artifact is retained by GitHub Actions for a limited period. To reproduce the Gemini run, add a repository Actions secret named `GEMINI_API_KEY`, open the [Gemini evaluation workflow](https://github.com/Khushi04092004/rules-vs-llms-fireai/actions/workflows/gemini-nyc311-evaluation.yml), select **Run workflow**, and run it on `main`. The workflow downloads the same 10,000-record sample, executes the hybrid pipeline with Gemini review enabled, and uploads the JSON output. The workflow is manual to avoid API usage on every push.

### Reproducible non-LLM sample benchmark

The [NYC 311 sample benchmark workflow](https://github.com/Khushi04092004/rules-vs-llms-fireai/actions/workflows/nyc311-sample.yml) downloads the same 10,000-record chronological sample, profiles it, runs the hybrid rule/statistical checks, and uploads JSON outputs.

- [Successful sample benchmark run](https://github.com/Khushi04092004/rules-vs-llms-fireai/actions/runs/50352362913)
- [Sample benchmark artifact](https://api.github.com/repos/Khushi04092004/rules-vs-llms-fireai/actions/artifacts/17252026189/zip)
- [Automated test run](https://github.com/Khushi04092004/rules-vs-llms-fireai/actions/runs/50353067742)

This sample is a reproducible smoke test and initial profile. It must not be interpreted as a random sample, a full-year benchmark, or evidence of production detection performance. NYC Open Data can change over time, so record the extraction date when generating a new dataset.

## Project A: tax engine

The tax engine is intentionally scoped to supported salary-only resident cases and exposes its calculation trace and validation errors. Unsupported or ambiguous deductions should be rejected or clarified rather than silently assumed.

**Important:** this is an engineering research implementation, not tax advice. Computations must be checked against the official Income Tax Department calculator before being described as rupee-exact. Thirty official calculator case comparisons have not yet been completed, and statutory/legal coverage has not been independently certified.

## Limitations and next validation steps

- Project A currently covers a limited salary-only scenario set; broader income sources, deductions, edge cases, and statutory interpretations need further validation.
- Thirty official Income Tax Department calculator comparisons remain outstanding.
- The NYC 311 evaluation covers only the 10,000-record chronological sample, not the complete calendar year.
- Detector findings are not labelled ground truth. A manually labelled evaluation set is needed to measure precision, recall, F1, and false-alarm rates.
- LLM latency, token usage, and API cost have not been benchmarked systematically.
- NYC 311 schema fields can vary across exports; profile each downloaded file before relying on column mappings.

## Repository reports

- `RESULTS_A.md` — Project A results and validation status.
- `RESULTS_B.md` — Project B data profile and benchmark results.
- `DECISION_MATRIX.md` — comparison and decision framework.
- `AI_USAGE.md` — AI tool usage and disclosure.
