"""Gemini adapters. These are deliberately disabled without a real API key."""
from __future__ import annotations
import os, json
from typing import Any

class GeminiUnavailable(RuntimeError):
    pass

def _client():
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise GeminiUnavailable("GEMINI_API_KEY is not configured; Gemini benchmark cannot run.")
    try:
        from google import genai
    except ImportError as exc:
        raise GeminiUnavailable("Install project dependencies to use Gemini.") from exc
    return genai.Client(api_key=key)

def extract_salary_facts(prompt: str) -> dict[str, Any]:
    client = _client()
    response = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL","gemini-2.0-flash"),
        contents=("Extract only explicitly stated salary-tax facts into JSON. "
                  "Do not infer missing values. Use null for unknowns. "
                  "Return keys: financial_year,basic_salary,hra_received,rent_paid,city_type,"
                  "other_salary_allowances,other_taxable_salary,section_80c,section_80ccd_1b,"
                  "section_80d_self_family,self_or_family_senior,section_80d_parents,"
                  "parents_senior,self_occupied_home_loan_interest,age_category. "
                  "Include clarification_questions for missing/ambiguous facts.\n"+prompt)
    )
    return json.loads(response.text)

def query_time_tax(prompt: str) -> str:
    client = _client()
    response = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL","gemini-2.0-flash"),
        contents=("You are a tax-rule research assistant. Do not guess. "
                  "Explain calculations and cite the supplied rule text. "
                  "This experimental path is not authoritative.\n"+prompt)
    )
    return response.text

def compile_rule_text(rule_text: str) -> str:
    client = _client()
    response = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL","gemini-2.0-flash"),
        contents=("Convert the following tax rule into a proposed Python function and "
                  "boundary tests. Return code only; it will require human review before use.\n"+rule_text)
    )
    return response.text
