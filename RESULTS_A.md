# Project A — Results and validation status

## Current implementation status

The deterministic engine covers the two requested financial years, old/new slab schedules, old-regime age-based basic exemption, standard deduction, HRA (simplified salary base), 80C, 80CCD(1B), 80D caps, self-occupied home-loan interest cap, Section 87A, surcharge, marginal relief, and 4% cess. Each result includes an itemized trace.

**This is not yet a validated tax product.** The current input contract assumes a resident individual and salary-only income. It does not yet model every eligibility condition (for example, complete HRA salary definition/DA treatment, all 80D medical-expense conditions, loan sanction/use conditions, employer NPS contribution, or all statutory exceptions). No 30-case official-calculator comparison has been performed, and no rupee-exact accuracy claim is made.

## Three-way comparison

| Approach | Implementation | Determinism | Accuracy / latency / cost |
|---|---|---|---|
| Hand-coded rules | `project_a/tax_engine.py` | Deterministic for identical structured inputs | Not yet independently validated; no measured latency/cost |
| Query-time LLM | Gemini adapter scaffold | Not guaranteed | Not benchmarked; no API key supplied |
| LLM-compiled rules | Rule compilation adapter scaffold | Executable output can be deterministic after review | Not benchmarked; generated rules require human legal review |

## Required experiments still outstanding

- The repository includes 400 generated slab-tax regression cases (100 gross-salary targets × 2 financial years × 2 regimes) checked against an independently stated slab schedule. These validate slab arithmetic and standard-deduction handling only; they do not establish end-to-end rupee accuracy or replace the required 30 official-calculator validations.
- Run at least 30 representative cases through the official Income Tax Department calculator and save evidence.
- The fixed 50-prompt corpus is stored in `project_a/prompts.py` and checked by `tests/test_prompt_corpus.py`. Parser accuracy/clarification quality has not yet been scored against a human-labeled gold set.
- Repeat the same inputs 10 times for LLM determinism; measure latency and actual free-tier usage/cost.
- Record FY 2025-26 change effort and silent failures from real controlled runs.

## Law references

- Income Tax Department, Salaried Individuals for AY 2026-27: https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1
- Income Tax Department, old/new regime FAQ: https://www.incometax.gov.in/iec/foportal/help/new-tax-vs-old-tax-regime-faqs
- Finance Bill 2025: https://indiabudget.gov.in/budget2025-26/doc/Finance_Bill.pdf

The Finance Act 2025 introduced the FY 2025-26 new-regime slabs and Section 87A rebate changes. Official guidance also confirms surcharge thresholds/rates and 4% cess. Always check the official calculator before treating an output as final.
