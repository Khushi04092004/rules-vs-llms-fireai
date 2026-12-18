from project_a.parser import parse_salary_description

def test_parser_extracts_explicit_facts():
    result=parse_salary_description("FY 2025-26, basic salary 900000, HRA 200000, rent 150000, metro")
    assert result["facts"]["financial_year"]=="2025-26"
    assert result["facts"]["basic_salary"]==900000
    assert result["facts"]["city_type"]=="metro"

def test_parser_asks_for_missing_year_and_salary():
    result=parse_salary_description("I want to compare old and new regime")
    assert len(result["clarification_questions"])>=2

def test_parser_does_not_guess_monthly_rent_annual_total():
    result=parse_salary_description("FY 2025-26 basic salary 900000 HRA 200000 monthly rent 15000 metro")
    assert "rent_paid" not in result["facts"]
    assert any("monthly or annual" in q for q in result["clarification_questions"])

def test_parser_flags_contradictory_city():
    result=parse_salary_description("FY 2025-26 basic salary 900000 metro and non-metro")
    assert any("both metro and non-metro" in q for q in result["clarification_questions"])
