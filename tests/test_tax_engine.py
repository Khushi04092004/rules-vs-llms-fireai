import pytest
from project_a.models import SalaryInput
from project_a.tax_engine import calculate_tax, compare_regimes

def base(**kwargs):
    values = dict(financial_year="2024-25", basic_salary=900000)
    values.update(kwargs)
    return SalaryInput(**values)

def test_new_regime_standard_deduction_and_rebate():
    result = calculate_tax(base(basic_salary=700000), "new")
    assert result.standard_deduction == 75000
    assert result.taxable_income == 625000
    assert result.total_tax == 0

def test_old_regime_hra_is_limited_by_least_of_three():
    result = calculate_tax(base(hra_received=200000, rent_paid=180000,
                                 city_type="non_metro"), "old")
    assert result.hra_exemption == min(200000, 180000-90000, 0.4*900000)

def test_new_regime_2025_26_rebate_threshold():
    data = base(financial_year="2025-26", basic_salary=1275000)
    result = calculate_tax(data, "new")
    assert result.taxable_income == 1200000
    assert result.rebate_87a == result.slab_tax

def test_old_deductions_not_applied_in_new_regime():
    data = base(section_80c=150000, section_80ccd_1b=50000)
    result = calculate_tax(data, "new")
    assert result.other_deductions == 0

def test_negative_values_rejected():
    with pytest.raises(ValueError):
        calculate_tax(base(section_80c=-1), "old")

def test_other_income_out_of_scope():
    with pytest.raises(ValueError):
        calculate_tax(base(other_income=1000), "old")

def test_regime_comparison_returns_trace():
    result = compare_regimes(base())
    assert result["recommended_regime"] in {"old","new"}
    assert result["old"]["trace"]

def test_new_regime_marginal_relief_just_above_12_lakh():
    data = base(financial_year="2025-26", basic_salary=1275001)
    result = calculate_tax(data, "new")
    assert result.taxable_income == 1200010
    assert result.slab_tax - result.rebate_87a <= result.taxable_income - 1200000

def test_old_regime_age_based_basic_exemption():
    data = base(basic_salary=300000, age_category="60_to_79")
    result = calculate_tax(data, "old")
    assert result.taxable_income == 250000
    assert result.slab_tax == 0
