"""400 deterministic regression cases against independently stated slab schedules."""
import pytest

from project_a.models import SalaryInput
from project_a.tax_engine import calculate_tax

NEW = {
    "2024-25": [(300_000, 0.00), (700_000, .05), (1_000_000, .10),
                (1_200_000, .15), (1_500_000, .20), (float("inf"), .30)],
    "2025-26": [(400_000, 0.00), (800_000, .05), (1_200_000, .10),
                (1_600_000, .15), (2_000_000, .20), (2_400_000, .25),
                (float("inf"), .30)],
}
OLD = [(250_000, 0.00), (500_000, .05), (1_000_000, .20),
       (float("inf"), .30)]


def independent_slab_tax(income, slabs):
    total = 0.0
    lower = 0
    for upper, rate in slabs:
        total += max(0, min(income, upper) - lower) * rate
        if income <= upper:
            break
        lower = upper
    return total


# 100 salary values × 2 financial years × 2 regimes = 400 cases.
SALARIES = [100_000 + i * 500_000 for i in range(100)]


@pytest.mark.parametrize("financial_year", ["2024-25", "2025-26"])
@pytest.mark.parametrize("regime", ["old", "new"])
@pytest.mark.parametrize("gross_salary", SALARIES)
def test_slab_tax_against_independent_schedule(financial_year, regime, gross_salary):
    data = SalaryInput(financial_year=financial_year, basic_salary=gross_salary)
    result = calculate_tax(data, regime)
    standard = min(gross_salary, 50_000 if regime == "old" else 75_000)
    expected_taxable = int((max(0, gross_salary - standard) + 5) // 10 * 10)
    slabs = NEW[financial_year] if regime == "new" else OLD
    assert result.standard_deduction == standard
    assert result.taxable_income == expected_taxable
    assert result.slab_tax == independent_slab_tax(expected_taxable, slabs)
