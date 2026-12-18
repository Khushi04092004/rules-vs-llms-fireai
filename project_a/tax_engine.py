"""Deterministic salary-only tax calculator with itemized trace.

Scope assumptions: resident individual, salary income only, no special-rate income.
The implementation deliberately raises on unsupported income heads. Validate against
the Income Tax Department calculator before using it for filing or claiming rupee accuracy.
"""
from __future__ import annotations
from dataclasses import dataclass,asdict
from .models import SalaryInput,Regime

@dataclass
class TaxResult:
    financial_year:str; regime:str; gross_salary:float; standard_deduction:float
    hra_exemption:float; other_deductions:float; taxable_income:int; slab_tax:float
    rebate_87a:float; surcharge:float; cess:float; total_tax:int; trace:list[dict]

NEW_SLABS={
 "2024-25":[(300000,0.0),(700000,.05),(1000000,.10),(1200000,.15),(1500000,.20),(float("inf"),.30)],
 "2025-26":[(400000,0.0),(800000,.05),(1200000,.10),(1600000,.15),(2000000,.20),(2400000,.25),(float("inf"),.30)],
}
OLD_SLABS={
 "below_60":[(250000,0.0),(500000,.05),(1000000,.20),(float("inf"),.30)],
 "60_to_79":[(300000,0.0),(500000,.05),(1000000,.20),(float("inf"),.30)],
 "80_plus":[(500000,0.0),(1000000,.20),(float("inf"),.30)],
}
def _round10(x:float)->int: return int((x+5)//10*10)
def _slab_tax(income:int,slabs:list[tuple[float,float]])->float:
    tax=lower=0.0
    for upper,rate in slabs:
        tax+=max(0,min(income,upper)-lower)*rate
        if income<=upper: break
        lower=upper
    return tax
def _surcharge_rate(income:int,regime:Regime)->float:
    if income<=5_000_000:return 0.0
    if income<=10_000_000:return .10
    if income<=20_000_000:return .15
    if income<=50_000_000:return .25
    return .25 if regime=="new" else .37
def _tax_with_surcharge(income:int,base_tax:float,regime:Regime,slabs:list[tuple[float,float]])->tuple[float,float]:
    rate=_surcharge_rate(income,regime); surcharge=base_tax*rate
    # Marginal relief at each surcharge threshold. Compare tax+surcharge with
    # tax at the threshold plus only the income exceeding that threshold.
    thresholds=[5_000_000,10_000_000,20_000_000,50_000_000]
    if regime=="new": thresholds=thresholds[:3]
    applicable=[threshold for threshold in thresholds if income>threshold]
    if applicable:
        threshold=max(applicable)
        base_at_threshold=_slab_tax(threshold,slabs)
        rate_at_threshold=_surcharge_rate(threshold,regime)
        ceiling=base_at_threshold*(1+rate_at_threshold)+(income-threshold)
        if base_tax+surcharge>ceiling: surcharge=max(0,ceiling-base_tax)
    return surcharge,rate
def calculate_tax(data:SalaryInput,regime:Regime)->TaxResult:
    data.validate(); fy=data.financial_year
    gross=data.basic_salary+data.hra_received+data.other_salary_allowances+data.other_taxable_salary
    trace=[{"item":"gross_salary","amount":gross,"basis":"Sum of supplied salary components"}]
    standard=min(gross,50_000 if regime=="old" else 75_000)
    trace.append({"item":"standard_deduction","amount":standard,"basis":"Old: ₹50,000; new: ₹75,000 for the covered years, limited to salary"})
    hra=0.0
    if regime=="old" and data.hra_received and data.rent_paid:
        if data.city_type is None: raise ValueError("city_type is required for HRA exemption.")
        city_fraction=.50 if data.city_type=="metro" else .40
        hra=min(data.hra_received,max(0,data.rent_paid-.10*data.basic_salary),city_fraction*data.basic_salary)
    trace.append({"item":"hra_exemption","amount":hra,"basis":"Least of actual HRA, rent less 10% of salary, and 50%/40% salary"})
    deductions=0.0
    if regime=="old":
        c=min(data.section_80c,150_000); p=min(data.section_80ccd_1b,50_000)
        self_cap=50_000 if data.self_or_family_senior else 25_000
        parent_cap=50_000 if data.parents_senior else 25_000
        dself=min(data.section_80d_self_family,self_cap); dparents=min(data.section_80d_parents,parent_cap)
        home=min(data.self_occupied_home_loan_interest,200_000)
        deductions=c+p+dself+dparents+home
        trace.extend([{"item":"80C","amount":c,"cap":150000},{"item":"80CCD(1B)","amount":p,"cap":50000},{"item":"80D_self_family","amount":dself,"cap":self_cap},{"item":"80D_parents","amount":dparents,"cap":parent_cap},{"item":"self_occupied_home_loan_interest","amount":home,"cap":200000}])
    else: trace.append({"item":"old_regime_deductions","amount":0,"basis":"Not allowed in this new-regime scope"})
    taxable=_round10(max(0,gross-standard-hra-deductions))
    slabs=NEW_SLABS[fy] if regime=="new" else OLD_SLABS[data.age_category]
    slab=_slab_tax(taxable,slabs)
    rebate=0.0; rebate_limit=500_000; rebate_cap=12_500
    if regime=="new":
        rebate_limit,rebate_cap=(700_000,25_000) if fy=="2024-25" else (1_200_000,60_000)
    if data.resident_individual and taxable<=rebate_limit: rebate=min(slab,rebate_cap)
    elif data.resident_individual and regime=="new" and taxable>rebate_limit:
        # Statutory marginal relief: tax after rebate cannot exceed excess income.
        rebate=min(slab,rebate_cap,max(0,slab-(taxable-rebate_limit)))
    after_rebate=max(0,slab-rebate)
    surcharge,surcharge_rate=_tax_with_surcharge(taxable,after_rebate,regime,slabs)
    cess=(after_rebate+surcharge)*.04
    total=_round10(after_rebate+surcharge+cess)
    trace.extend([
      {"item":"taxable_income","amount":taxable,"basis":"Rounded to nearest ₹10 under section 288A"},
      {"item":"slab_tax","amount":slab,"basis":f"Covered {fy} {regime} slab schedule"},
      {"item":"87A_rebate","amount":rebate,"basis":f"Resident-only rebate; limit ₹{rebate_limit:,}, cap ₹{rebate_cap:,}; new-regime marginal relief applied where eligible"},
      {"item":"surcharge","amount":surcharge,"rate":surcharge_rate,"basis":"Applicable surcharge rate with threshold marginal relief"},
      {"item":"cess","amount":cess,"basis":"4% health and education cess on tax plus surcharge"},
      {"item":"total_tax","amount":total,"basis":"Rounded to nearest ₹10 under section 288B"},
    ])
    return TaxResult(fy,regime,gross,standard,hra,deductions,taxable,slab,rebate,surcharge,cess,total,trace)
def compare_regimes(data:SalaryInput)->dict:
    old=calculate_tax(data,"old"); new=calculate_tax(data,"new")
    recommended="old" if old.total_tax<new.total_tax else "new"
    return {"old":asdict(old),"new":asdict(new),"recommended_regime":recommended,"difference":abs(old.total_tax-new.total_tax),
      "warning":"Research implementation only. HRA salary-base details, certain deduction eligibility/conditions, special cases and official-calculator validation remain outstanding."}
