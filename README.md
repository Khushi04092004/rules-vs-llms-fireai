# Rules vs LLMs — Fire AI Take-Home

A reproducible research project comparing deterministic rules, query-time LLM reasoning, and LLM-compiled rules for Indian salary-tax calculations, plus rule/statistical/LLM data-quality checks on NYC 311 requests.

> **Status:** implementation scaffold and deterministic components are being built. Do not treat unrun measurements or unverified legal cases as benchmark results. Gemini calls require a user-supplied API key.

## Scope
- Project A: salary-only tax engine for FY 2024-25 (AY 2025-26) and FY 2025-26 (AY 2026-27), explicit input validation, rule trace, test harness, and Gemini adapters.
- Project B: NYC 311 profiling interface, controlled corruption injection, declarative/statistical/LLM detector interfaces, and hybrid orchestration.
- Reports distinguish measured results, estimates, and not-yet-run experiments.

## Quick start
Python 3.10+ recommended.

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
cp .env.example .env        # optional; add GEMINI_API_KEY locally
python -m pytest
python scripts/run_all.py
```

No API key is needed for deterministic tests. Gemini-backed paths fail closed with a clear configuration error when the key is absent. Never commit `.env`.

## Data
Project B expects a CSV export of NYC 311 Service Requests created in calendar year 2023. Download it from the NYC Open Data dataset referenced by the assignment and place it at `data/nyc_311_2023.csv`. Large files should be processed in chunks. The repository does not bundle the full dataset.

## Important limitations
- This is an engineering research implementation, not tax advice.
- Tax computations must be validated against the official Income Tax Department calculator before being described as rupee-exact. Any unsupported/ambiguous deduction is rejected or marked for clarification rather than silently guessed.
- LLM results, costs, latency, and detection rates must be populated by actual runs. No benchmark values are fabricated.
- Project B schema fields vary by NYC 311 export version; profile the downloaded file before mapping columns.

## Deliverables
See `RESULTS_A.md`, `RESULTS_B.md`, `DECISION_MATRIX.md`, and `AI_USAGE.md`.
