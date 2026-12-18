# Project B — Results and validation status

## Dataset

Source: NYC Open Data, **311 Service Requests from 2020 to Present**, dataset ID `erm2-nwe9`: https://data.cityofnewyork.us/Social-Services/311-Service-Requests-from-2020-to-Present/erm2-nwe9

The repository includes a streaming downloader for rows with `created_date` in calendar year 2023 and a raw-data profiler. The full dataset is not committed. Because NYC Open Data is updated over time, record the extraction date and preserve the exact CSV used for every benchmark.

## Implemented components

- Raw profile: row/column counts, null counts/rates, distinct counts, duplicates, date parse failures, temporal ordering, coordinate ranges.
- Controlled corruption injection: renamed/dropped column, numeric-as-string, mixed date formats, coordinate swap, exact/near duplicates, agency null spike, closed-before-created, ZIP mismatch, complaint/descriptor mismatch, status/resolution contradiction, and PII injection.
- Rule detector: required schema, temporal ordering, coordinate bounds, PII patterns, selected semantic contradictions.
- Statistical detector: null-rate spikes, numeric tails, duplicate and repeated-signature signals.
- Optional Gemini review, disabled unless explicitly requested and configured.

## Measurements

No NYC 311 extract has yet been downloaded and profiled in this environment. Therefore there are **no measured raw-data issue counts, detection rates, false-alarm rates, laptop throughput, or per-million-row costs** to report. The corruption injector and detectors have unit tests, but synthetic unit tests are not a substitute for the required clean/corrupted batch benchmark.

| Problem family | Rules | Statistical/ML | LLM |
|---|---|---|---|
| Schema/type/date/coordinates | Implemented partial checks | Some batch signals | Not benchmarked |
| Duplicates/null spikes | Partial | Implemented signals | Not benchmarked |
| Semantic mismatch/contradiction | Partial heuristics | Not yet robustly modeled | Optional review only |
| PII | Email/phone pattern checks | Not implemented | Optional review only |

## Hybrid design

Run deterministic checks on every row, batch statistics on each batch, and use Gemini only for a small sample of flagged records. LLM output is treated as a review signal, not an authoritative mutation. No end-to-end cost or latency claim is made until measured on the actual 2023 extract.

## Scale design

At 50M rows/day, partition ingestion by customer/schema and time window; apply vectorized schema/range/date checks at ingestion, maintain per-customer baselines for drift/null-rate monitoring, deduplicate with stable keys plus time-bounded fingerprints, and route only ambiguous flagged examples to an LLM. Keep raw records immutable, store findings with rule version, input hash, timestamp and evidence, and enforce PII redaction before external model calls. Capacity and cost figures remain to be measured; do not infer them from this prototype.
