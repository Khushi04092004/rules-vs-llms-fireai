# Tax-law source register

This project models salary-only income tax for resident individuals for FY 2024-25
(AY 2025-26) and FY 2025-26 (AY 2026-27). The links below are the controlling
starting points for manual verification. The code is a research implementation,
not a substitute for the Act, Rules, notifications, or official calculator.

| Topic | Official source | How used / limitation |
|---|---|---|
| Regime comparison, HRA availability, standard deduction and Chapter VI-A restrictions | [Income Tax Department: New vs Old Regime FAQs](https://www.incometax.gov.in/iec/foportal/help/new-tax-vs-old-tax-regime-faqs) | Confirms old/new regime distinction; detailed eligibility still requires section/rule-level review. |
| FY 2024-25 slabs and rebate | [Income Tax Department: AY 2025-26 salaried individual page](https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-3) | Used for FY 2024-25 new-regime rates and rebate limits. |
| FY 2025-26 slabs, surcharge, rebate and cess | [Income Tax Department: AY 2026-27 salaried individual page](https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1) | Used for FY 2025-26 slab structure and current guidance; verify updates before use. |
| Finance Act 2025 amendments | [India Budget 2025 — Finance Bill](https://www.indiabudget.gov.in/budget2025-26/doc/Finance_Bill.pdf) | Primary legislative source for FY 2025-26 changes; read enacted Finance Act for final law. |
| Salary income computation | [Income Tax Department tutorial: Calculation of taxable salary income](https://incometaxindia.gov.in/tutorials/78.calculation-of-taxable-salary-income.pdf) | Background on salary computation and allowances; project input model omits some salary-base components. |

## Explicit implementation boundaries

- Only salary income is accepted; non-salary income is rejected.
- HRA uses basic salary as a simplified salary base. Qualifying dearness allowance
  and commission linked to turnover are not separately modeled. Do not claim full
  statutory HRA precision for those cases.
- Section 80D uses capped claimed amounts; preventive check-up sub-limits,
  payment-mode rules, and detailed family eligibility are not fully modeled.
- Section 80C/80CCD(1B) and self-occupied home-loan interest are capped at their
  headline limits; underlying instrument/loan eligibility conditions are not
  independently verified by this prototype.
- Special-rate income, capital gains, deductions under employer NPS contribution,
  surcharge exceptions, and other special cases are outside the supported scope.
- A human reviewer must check every legal rule change and compare outputs with
  the official Income Tax Department calculator before asserting rupee-exactness.
