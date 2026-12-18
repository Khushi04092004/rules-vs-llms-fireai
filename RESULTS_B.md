# Project B — Results and validation status

## Dataset

Source: NYC Open Data, **311 Service Requests from 2020 to Present**, dataset ID `erm2-nwe9`: https://data.cityofnewyork.us/Social-Services/311-Service-Requests-from-2020-Present/erm2-nwe9

A reproducible GitHub Actions sample run successfully downloaded and processed 10,000 records from calendar year 2023. The sample is ordered by `created_date, unique_key` and therefore represents the earliest records in the year, not a random or statistically representative sample. The full dataset is not committed. Because NYC Open Data is updated over time, record the extraction date and preserve the exact CSV used for every benchmark.

- Successful benchmark run: https://github.com/Khushi04092004/rules-vs-llms-fireai/actions/runs/50353067697
- Artifact containing profile and hybrid findings JSON (30-day retention): https://github.com/Khushi04092004/rules-vs-llms-fireai/actions/runs/50353067697/artifacts

## Initial measured sample profile

| Metric | Observed value |
|---|---:|
| Rows processed | 10,000 |
| Columns | 44 |
| Exact duplicate rows | 0 |
| Unparseable created dates | 0 |
| Unparseable closed dates | 0 |
| Closed-before-created records | 0 |
| Latitude out of global range | 0 |
| Longitude out of global range | 0 |

These are profile checks on this sample only. A zero count does not establish that the full-year dataset is clean.

## Implemented components

- Raw profile: row/column counts, null counts/rates, distinct counts, duplicates, date parse failures, temporal ordering, coordinate ranges.
- Controlled corruption injection: renamed/dropped column, numeric-as-string, mixed date formats, coordinate swap, exact/near duplicates, agency null spike, closed-before-created, ZIP mismatch, complaint/descriptor mismatch, status/resolution contradiction, and PII injection.
- Rule detector: required schema, temporal ordering, coordinate bounds, PII patterns, selected semantic contradictions.
- Statistical detector: null-rate spikes, numeric tails, duplicate and repeated-signature signals.
- Optional Gemini review, disabled unless explicitly requested and configured.

## Measurements still outstanding

The 10,000-row sample pipeline completed and generated profile/findings JSON artifacts. However, the current run is a smoke-test and initial profile, not a labelled clean/corrupted benchmark. There are **no validated detection precision/recall, false-alarm rates, laptop throughput, or per-million-row cost measurements** to report. The full calendar-year extract has not yet been profiled end-to-end. Synthetic unit tests are not a substitute for a labelled real-data benchmark.

| Problem family | Rules | Statistical/ML | LLM |
|---|---|---|---|
| Schema/type/date/coordinates | Implemented partial checks | Some batch signals | Not benchmarked |
| Duplicates/null spikes | Partial | Implemented signals | Not benchmarked |
| Semantic mismatch/contradiction | Partial heuristics | Not yet robustly modeled | Optional review only |
| PII | Email/phone pattern checks | Not implemented | Optional review only |

## Hybrid design

Run deterministic checks on every row, batch statistics on each batch, and use Gemini only for a small sample of flagged records. LLM output is treated as a review signal, not an authoritative mutation. No end-to-end cost or latency claim is made until measured on the full 2023 extract.

## Scale design

At 50M rows/day, partition ingestion by customer/schema and time window; apply vectorized schema/range/date checks at ingestion, maintain per-customer baselines for drift/null-rate monitoring, deduplicate with stable keys plus time-bounded fingerprints, and route only ambiguous flagged examples to an LLM. Keep raw records immutable, store findings with rule version, input hash, timestamp and evidence, and enforce PII redaction before external model calls. Capacity and cost figures remain to be measured; do not infer them from this prototype.
