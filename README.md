# Rules vs LLMs — Fire AI Take-Home

A reproducible research project comparing deterministic rules, query-time LLM reasoning, and LLM-compiled rules for Indian salary-tax calculations, plus rule/statistical/LLM data-quality checks on NYC 311 requests.

> **Implementation status:** deterministic tests pass on GitHub Actions. The reproducible NYC 311 sample benchmark also completed successfully on GitHub Actions using 10,000 records from calendar year 2023. This is an initial chronological sample, not a full-year or statistically representative benchmark. Gemini-backed evaluation and official tax-calculator validation remain pending; no unrun measurements or unverified legal cases are presented as results.

## Scope
- Project A: salary-only tax engine for FY 2024-25 (AY 2025-26) and FY 2025-26 (AY 2026-27), explicit input validation, rule trace, test harness, and Gemini adapters.
- Project B: NYC 311 profiling interface, controlled corruption injection, declarative/statistical/LLM detector interfaces, and hybrid orchestration.
- Reports distinguish measured results, estimates, and not-yet-run experiments.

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

No API key is needed for deterministic tests. Gemini-backed paths fail closed with a clear configuration error when the key is absent. Never commit `.env`.

## Data
Download the official calendar-year 2023 extract with `python scripts/download_nyc_311.py`. It streams pages into `data/nyc_311_2023.csv` rather than keeping the full response in memory. Profile it with `python scripts/profile_nyc_311.py --input data/nyc_311_2023.csv`. The dataset is intentionally not committed. The source is NYC Open Data dataset `erm2-nwe9`; the dataset is updated over time, so record the extraction date alongside any reported profile.

Run the data-quality pipeline with `python scripts/run_project_b.py --input data/nyc_311_2023.csv`. Add `--llm` only when `GEMINI_API_KEY` is configured.

### Gemini-assisted evaluation (manual, API-key required)
A separate [Gemini NYC 311 evaluation workflow](https://github.com/Khushi04092004/rules-vs-llms-fireai/actions/workflows/gemini-nyc311-evaluation.yml) is available under **Actions**. Add the repository Actions secret named `GEMINI_API_KEY`, open that workflow, choose **Run workflow**, and start it on `main`. It downloads the same reproducible 10,000-record sample, runs the hybrid pipeline with Gemini review enabled (up to 25 candidate records), and uploads the JSON output as an artifact. The workflow is manual so API usage is not triggered on every push. A configured secret is not evidence of a successful LLM run; report Gemini results only after the workflow completes successfully and its artifact is inspected.

### Reproducible GitHub Actions sample benchmark
The workflow [NYC 311 sample benchmark](https://github.com/Khushi04092004/rules-vs-llms-fireai/actions/workflows/nyc311-sample.yml) downloads 10,000 records from calendar year 2023, profiles them, runs the hybrid rule/statistical checks, and uploads JSON outputs as a workflow artifact.

- Successful run: [view benchmark run](https://github.com/Khushi04092004/rules-vs-llms-fireai/actions/runs/50352362913)
- Artifact: [download sample benchmark outputs](https://api.github.com/repos/Khushi04092004/rules-vs-llms-fireai/actions/artifacts/17252026189/zip)
- Automated tests: [view successful test run](https://github.com/Khushi04092004/rules-vs-llms-fireai/actions/runs/50352362985)

The 10,000 records are an earliest-chronological sample ordered by creation date and unique key. It is useful as a reproducible smoke-test and initial profile, but must not be interpreted as a random sample, a full-year benchmark, or evidence of production detection performance. The artifact is retained by GitHub Actions for a limited period.

## Important limitations
- This is an engineering research implementation, not tax advice.
- Tax computations must be validated against the official Income Tax Department calculator before being described as rupee-exact. Any unsupported/ambiguous deduction is rejected or marked for clarification rather than silently guessed.
- Thirty official tax-calculator case comparisons have not yet been completed.
- Gemini evaluation, LLM latency/cost measurements, and LLM-vs-rule comparisons require a configured API key and have not yet been run.
- Project B's current CI benchmark covers only the 10,000-record chronological sample. Full-year profiling and measured false-positive/false-negative rates require a complete dataset and labelled ground truth.
- Project B schema fields vary by NYC 311 export version; profile the downloaded file before mapping columns.

## Deliverables
See `RESULTS_A.md`, `RESULTS_B.md`, `DECISION_MATRIX.md`, and `AI_USAGE.md`.
