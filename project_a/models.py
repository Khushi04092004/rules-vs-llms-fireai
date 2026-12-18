"""Validated, explicit input contract for salary-only tax calculations."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Literal

Regime = Literal["old", "new"]
FinancialYear = Literal["2024-25", "2025-26"]

@dataclass(frozen=True)
class SalaryInput:
    financial_year: FinancialYear
    basic_salary: float
    hra_received: float = 0.0
    rent_paid: float = 0.0
    city_type: Literal["metro", "non_metro"] | None = None
    other_salary_allowances: float = 0.0
    other_taxable_salary: float = 0.0
    section_80c: float = 0.0
    section_80ccd_1b: float = 0.0
    section_80d_self_family: float = 0.0
    self_or_family_senior: bool = False
    section_80d_parents: float = 0.0
    parents_senior: bool = False
    self_occupied_home_loan_interest: float = 0.0
    age_category: Literal["below_60", "60_to_79", "80_plus"] = "below_60"
    resident_individual: bool = True
    other_income: float = 0.0
    notes: tuple[str, ...] = field(default_factory=tuple)

    def validate(self) -> None:
        numeric = (
            self.basic_salary, self.hra_received, self.rent_paid,
            self.other_salary_allowances, self.other_taxable_salary,
            self.section_80c, self.section_80ccd_1b,
            self.section_80d_self_family, self.section_80d_parents,
            self.self_occupied_home_loan_interest, self.other_income,
        )
        if any(x < 0 for x in numeric):
            raise ValueError("Salary, rent, deductions and income values cannot be negative.")
        if self.rent_paid > 0 and self.hra_received > 0 and self.city_type is None:
            raise ValueError("city_type is required to calculate HRA exemption.")
        if self.other_income:
            raise ValueError("This assignment scope supports salary income only; other_income must be zero.")
        if self.basic_salary + self.hra_received + self.other_salary_allowances + self.other_taxable_salary <= 0:
            raise ValueError("At least one positive salary component is required.")
