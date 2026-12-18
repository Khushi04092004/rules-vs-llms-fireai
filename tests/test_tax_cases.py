"""400 deterministic reference cases: 100 incomes x 2 regimes x 2 financial years.

The oracle below is intentionally separate from the production tax-engine functions.
These are engineering regression expectations, not official-calculator validations.
"""
import random
import pytest
from project_a.models import SalaryInput
from project_a.tax_engine import calculate_tax

def oracle(income,fy,regime):
    if regime=="new":
        slabs=([(300000,0),(700000,.05),(1000000,.10),(1200000,.15),(1500000,.20),(float("inf"),.30)] if fy=="2024-25" else
               [(400000,0),(800000,.05),(1200000,.10),(1600000,.15),(2000000,.20),(2400000,.25),(float("inf"),.30)])
        rebate_limit,rebate_cap=(700000,25000) if fy=="2024-25" else (1200000,60000)
    else:
        slabs=[(250000,0),(500000,.05),(1000000,.20),(float("inf"),.30)]
        rebate_limit,rebate_cap=500000,12500
    lower=tax=0
    for upper,rate in slabs:
        tax+=max(0,min(income,upper)-lower)*rate
        if income<=upper: break
        lower=upper
    rebate=min(tax,rebate_cap) if income<=rebate_limit else 0
    if regime=="new" and income>rebate_limit:
        rebate=min(tax,rebate_cap,max(0,tax-(income-rebate_limit)))
    tax=max(0,tax-rebate)
    rate=0 if income<=5000000 else .10 if income<=10000000 else .15 if income<=20000000 else .25 if income<=50000000 else (.25 if regime=="new" else .37)
    surcharge=tax*rate
    boundaries=[5000000,10000000,20000000]+([] if regime=="new" else [50000000])
    eligible=[b for b in boundaries if income>b]
    if eligible:
        boundary=max(eligible); threshold_tax=0; low=0
        for upper,r in slabs:
            threshold_tax+=max(0,min(boundary,upper)-low)*r
            if boundary<=upper: break
            low=upper
        threshold_rate=0 if boundary<=5000000 else .10 if boundary<=10000000 else .15 if boundary<=20000000 else .25
        surcharge=max(0,min(surcharge,threshold_tax*(1+threshold_rate)+income-boundary-tax))
    cess=(tax+surcharge)*.04
    return int((tax+surcharge+cess+5)//10*10)

rng=random.Random(2026)
BASE=[250000,250010,299990,300000,300010,400000,400010,499990,500000,500010,625000,699990,700000,700010,800000,800010,999990,1000000,1000010,1199990,1200000,1200010,1499990,1500000,1500010,1999990,2000000,2000010,2399990,2400000,2400010,3000000,4999990,5000000,5000010,7500000,9999990,10000000,10000010,15000000,19999990,20000000,20000010,30000000,49999990,50000000,50000010,75000000,100000000]
INCOMES=BASE+[rng.randrange(100000,100000001)//10*10 for _ in range(50)]
CASES=[(income,fy,regime) for income in INCOMES for fy in ("2024-25","2025-26") for regime in ("old","new")]

@pytest.mark.parametrize("taxable_target,fy,regime",CASES)
def test_generated_expected_tax(taxable_target,fy,regime):
    standard=50000 if regime=="old" else 75000
    data=SalaryInput(financial_year=fy,basic_salary=taxable_target+standard)
    result=calculate_tax(data,regime)
    assert result.taxable_income==taxable_target
    assert result.total_tax==oracle(taxable_target,fy,regime)
