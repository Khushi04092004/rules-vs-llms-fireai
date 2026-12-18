"""Deterministic salary-tax calculation with an itemized audit trace.

This is a research implementation. Legal edge cases and calculator agreement
must be verified against the official calculator before claiming completeness.
"""
from __future__ import annotations
from dataclasses import dataclass, asdict
from .models import SalaryInput, Regime

@dataclass
class TaxResult:
    financial_year: str
    regime: str
    gross_salary: float
    standard_deduction: float
    hra_exemption: float
    other_deductions: float
    taxable_income: int
    slab_tax: float
    rebate_87a: float
    surcharge: float
    cess: float
    total_tax: int
    trace: list[dict]

SLABS = {
    ("2024-25", "old"): [(250000,0.0),(500000,0.05),(1000000,0.20),(float("inf"),0.30)],
    ("2024-25", "new"): [(300000,0.0),(700000,0.05),(1000000,0.10),(1200000,0.15),(1500000,0.20),(float("inf"),0.30)],
    ("2025-26", "old"): [(250000,0.0),(500000,0.05),(1000000,0.20),(float("inf"),0.30)],
    ("2025-26", "new"): [(400000,0.0),(800000,0.05),(1200000,0.10),(1600000,0.15),(2000000,0.20),(2400000,0.25),(float("inf"),0.30)],
}

def _slab_tax(income: int, slabs: list[tuple[float,float]]) -> float:
    tax, lower = 0.0, 0.0
    for upper, rate in slabs:
        taxable = max(0, min(income, upper) - lower)
        tax += taxable * rate
        if income <= upper:
            break
        lower = upper
    return tax

def _round_income(value: float) -> int:
    # Section 288A: total income rounded to nearest multiple of ₹10.
    return int((value + 5) // 10 * 10)

def calculate_tax(data: SalaryInput, regime: Regime) -> TaxResult:
    data.validate()
    fy = data.financial_year
    gross = data.basic_salary + data.hra_received + data.other_salary_allowances + data.other_taxable_salary
    trace: list[dict] = [{"item":"gross_salary","amount":gross,"basis":"Sum of supplied salary components"}]
    standard = 50000 if regime == "old" else 75000
    trace.append({"item":"standard_deduction","amount":standard,"basis":"Salary standard deduction; FY and regime-specific amount"})
    hra = 0.0
    if regime == "old" and data.hra_received and data.rent_paid:
        if data.city_type is None:
            raise ValueError("city_type is required for HRA exemption.")
        city_fraction = 0.50 if data.city_type == "metro" else 0.40
        hra = min(data.hra_received, max(0.0, data.rent_paid - 0.10 * data.basic_salary),
                  city_fraction * data.basic_salary)
    trace.append({"item":"hra_exemption","amount":hra,"basis":"Old regime: least of actual HRA, rent minus 10% of salary, and 50%/40% of salary"})
    deductions = 0.0
    if regime == "old":
        sec80c = min(data.section_80c, 150000)
        sec80ccd = min(data.section_80ccd_1b, 50000)
        self_cap = 50000 if data.self_or_family_senior else 25000
        parent_cap = 50000 if data.parents_senior else 25000
        sec80d_self = min(data.section_80d_self_family, self_cap)
        sec80d_parents = min(data.section_80d_parents, parent_cap)
        home = min(data.self_occupied_home_loan_interest, 200000)
        deductions = sec80c + sec80ccd + sec80d_self + sec80d_parents + home
        trace.extend([
            {"item":"80C","amount":sec80c,"cap":150000},
            {"item":"80CCD(1B)","amount":sec80ccd,"cap":50000},
            {"item":"80D_self_family","amount":sec80d_self,"cap":self_cap},
            {"item":"80D_parents","amount":sec80d_parents,"cap":parent_cap},
            {"item":"self_occupied_home_loan_interest","amount":home,"cap":200000},
        ])
    else:
        trace.append({"item":"old_regime_deductions","amount":0,"basis":"Not applied under new regime in this scope"})
    taxable = _round_income(max(0.0, gross - standard - hra - deductions))
    slab = _slab_tax(taxable, SLABS[(fy, regime)])
    rebate_limit = 500000
    rebate_cap = 12500
    if regime == "new" and fy == "2025-26":
        rebate_limit, rebate_cap = 1200000, 60000
    elif regime == "new":
        rebate_limit, rebate_cap = 700000, 25000
    rebate = min(slab, rebate_cap) if taxable <= rebate_limit else 0.0
    after_rebate = max(0.0, slab - rebate)
    surcharge = 0.0
    # Surcharge thresholds/rates and marginal relief require additional validation.
    cess = (after_rebate + surcharge) * 0.04
    total = int((after_rebate + surcharge + cess) + 0.5)
    trace.extend([
        {"item":"taxable_income","amount":taxable,"basis":"Rounded under Section 288A"},
        {"item":"slab_tax","amount":slab,"basis":f"Published {fy} {regime} slab schedule"},
        {"item":"87A_rebate","amount":rebate,"basis":"Regime/year rebate threshold and cap"},
        {"item":"surcharge","amount":surcharge,"basis":"NOT IMPLEMENTED: surcharge and marginal relief need completion/verification"},
        {"item":"cess","amount":cess,"basis":"4% health and education cess"},
        {"item":"total_tax","amount":total,"basis":"Rounded under Section 288B"},
    ])
    return TaxResult(fy, regime, gross, standard, hra, deductions, taxable, slab, rebate,
                     surcharge, cess, total, trace)

def compare_regimes(data: SalaryInput) -> dict:
    old = calculate_tax(data, "old")
    new = calculate_tax(data, "new")
    recommended = "old" if old.total_tax < new.total_tax else "new"
    return {"old":asdict(old),"new":asdict(new),"recommended_regime":recommended,
            "difference":abs(old.total_tax-new.total_tax),
            "warning":"Research scaffold: surcharge/marginal relief and further statutory edge cases are not yet implemented."}
