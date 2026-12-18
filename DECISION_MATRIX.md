# Decision Matrix

| Component / check | Candidate | Decision | Evidence required / rationale |
|---|---|---|---|
| Tax arithmetic and slabs | Rules | Rules | Exact reproducibility, auditable clause trace; never delegate arithmetic to a probabilistic model. |
| Tax input extraction | LLM + schema validation | Hybrid | LLM can interpret varied phrasing; required fields, types, and contradictions are checked deterministically. |
| Missing/ambiguous tax facts | Clarification workflow | Rules + LLM | Never infer regime-critical facts or missing deduction eligibility. |
| Annual tax-rule updates | Reviewed compiled rules | Human-reviewed hybrid | LLM may draft a change, but a reviewer and boundary regression suite approve it. |
| 311 column/type checks | Declarative schema | Rules | Cheap, explainable, deterministic. |
| 311 range/null/volume anomalies | Statistical | Statistics | Batch context is needed; thresholds calibrated on clean historical data. |
| Free-text contradiction / PII review | LLM candidate | Hybrid | Use sampled/flagged records only; deterministic patterns first; privacy controls required. |
| Cross-field consistency | Rules + statistical | Hybrid | Explicit mappings where known; anomaly models for changing distributions. |

Measurements are intentionally pending. Final decisions must be updated with actual detection, false-alarm, latency, and cost results.
