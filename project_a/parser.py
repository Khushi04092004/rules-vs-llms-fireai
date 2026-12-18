"""Conservative natural-language parser: extract explicit facts and ask instead of guessing."""
from __future__ import annotations
import re
from typing import Any
from .llm_adapters import extract_salary_facts

AMOUNT=re.compile(r"(?:₹|rs\.?\s*)?([0-9][0-9,]*(?:\.\d+)?)",re.I)
def _money_after(text:str,labels:list[str]):
    for label in labels:
        match=re.search(label+r"\s*(?:is|of|=|:)?\s*(?:₹|rs\.?\s*)?([0-9][0-9,]*(?:\.\d+)?)",text,re.I)
        if match: return float(match.group(1).replace(",",""))
    return None

def parse_salary_description(text:str,*,use_llm:bool=False)->dict[str,Any]:
    if use_llm:
        facts=extract_salary_facts(text)
        questions=facts.pop("clarification_questions",[])
        return {"facts":facts,"clarification_questions":questions,"parser":"gemini"}
    lower=text.lower(); facts={}; contradictions=[]
    year=re.search(r"fy\s*(2024\s*[-/]\s*25|2025\s*[-/]\s*26)",lower)
    if year: facts["financial_year"]=re.sub(r"\s","",year.group(1)).replace("/","-")
    for field,labels in {
      "basic_salary":[r"basic(?: salary)?",r"base salary"],
      "hra_received":[r"hra(?: received)?",r"house rent allowance"],
      "rent_paid":[r"rent(?: paid)?",r"monthly rent"],
      "section_80c":[r"80c"],
      "section_80ccd_1b":[r"80ccd\s*\(?1b\)?"],
      "section_80d_self_family":[r"80d(?: self| family)?"],
      "section_80d_parents":[r"80d parents"],
      "self_occupied_home_loan_interest":[r"home loan interest",r"housing loan interest"],
    }.items():
        value=_money_after(lower,labels)
        if value is not None: facts[field]=value
    has_nonmetro=("non-metro" in lower or "non metro" in lower)
    has_metro=bool(re.search(r"(?<!non-)\bmetro\b",lower))
    if has_nonmetro and has_metro: contradictions.append("City type is described as both metro and non-metro.")
    elif has_nonmetro: facts["city_type"]="non_metro"
    elif has_metro: facts["city_type"]="metro"
    if "senior citizen parent" in lower or "senior parents" in lower: facts["parents_senior"]=True
    if "i am senior" in lower or "senior citizen" in lower: facts["age_category"]="60_to_79"
    if "80 years" in lower or "80+" in lower: facts["age_category"]="80_plus"
    if "new regime" in lower: facts["requested_regime"]="new"
    elif "old regime" in lower: facts["requested_regime"]="old"
    questions=list(contradictions)
    if re.search(r"rent.{0,30}(?:per month|monthly)|monthly rent",lower):
        facts.pop("rent_paid",None)
        questions.append("Is the rent amount monthly or annual? Please provide the annual rent paid for the financial year.")
    if "financial_year" not in facts: questions.append("Which financial year should I use: FY 2024-25 or FY 2025-26?")
    if "basic_salary" not in facts: questions.append("What is your annual basic salary?")
    if facts.get("hra_received",0)>0 and facts.get("rent_paid",0)>0 and "city_type" not in facts: questions.append("Do you live in a metro or non-metro city?")
    if re.search(r"\b(?:salary|income)\b",lower) and re.search(r"\b(?:lakhs?|lpa)\b",lower) and not facts:
        questions.append("Please specify the annual amount and whether it is gross salary or basic salary.")
    return {"facts":facts,"clarification_questions":questions,"parser":"conservative_regex","warning":"Only explicitly recognized facts are extracted; unrecognized statements are not inferred."}
