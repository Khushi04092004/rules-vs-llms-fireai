"""Fifty fixed natural-language prompts for parser/clarification evaluation.

These prompts are evaluation inputs, not expected tax answers. Some are deliberately
incomplete, contradictory, or contain assumptions that the parser must reject.
"""
PROMPTS = [
  "Calculate my salary tax for FY 2024-25. Basic salary is ₹900000.",
  "FY 2025-26, gross salary ₹12,75,000, compare both regimes.",
  "Basic ₹8 lakh, HRA ₹2 lakh, rent ₹1.8 lakh, metro city, FY 2024-25.",
  "Basic salary 900000, HRA 200000, rent 15000 per month, non-metro, old regime.",
  "FY 2025-26 new regime salary 1275010; tell me tax after rebate.",
  "FY 2024-25 new regime salary 775000, include standard deduction.",
  "Old regime: salary 14 lakh, 80C 1.5 lakh, 80CCD(1B) 50k.",
  "Salary 18 lakh, parents are senior citizens, 80D parents 50000, old regime.",
  "Self and family are senior citizens; claim 80D 50000.",
  "Home loan interest 2.4 lakh on self-occupied house; salary 15 lakh, old regime.",
  "Basic 10 lakh, HRA 3 lakh, rent 2.4 lakh, metro, 80C 1 lakh.",
  "FY 2025-26 salary 12 lakh, old regime, 80C 1.5 lakh.",
  "FY 2025-26 salary 12 lakh, new regime, 80C 1.5 lakh.",
  "FY 2024-25 salary 7 lakh, resident individual, new regime.",
  "FY 2024-25 salary 7 lakh, non-resident, new regime.",
  "FY 2025-26 salary 12 lakh, non-resident, new regime.",
  "Salary ₹50 lakh in FY 2025-26, compare surcharge impact under both regimes.",
  "Salary ₹1 crore in FY 2024-25; calculate surcharge and cess.",
  "Salary ₹2 crore in FY 2025-26, new regime.",
  "Salary ₹5.1 crore in FY 2025-26, old regime.",
  "Salary ₹5.1 crore in FY 2025-26, new regime.",
  "Basic salary 500000, age 65, old regime, FY 2024-25.",
  "Basic salary 500000, age 82, old regime, FY 2024-25.",
  "Basic 3 lakh, age 65, old regime.",
  "Basic 3 lakh, age 45, old regime.",
  "FY 2024-25 meri salary 9 lakh hai, new regime mein kitna tax lagega?",
  "FY 2025-26 mein 12.75 lakh salary par new regime tax zero hai kya?",
  "Mera basic 8 lakh hai aur HRA 2 lakh; rent 20 hazaar mahina hai.",
  "Old regime mein 80C 1.8 lakh invest kiya hai, kitna deduction milega?",
  "Parents senior citizen hain, 80D mein 60,000 diya hai.",
  "Main metro mein rehta hoon, basic 10 lakh, HRA 3 lakh, rent 25k monthly.",
  "Salary 15 LPA hai, tax batao.",
  "Income 12 lakh hai. Regime choose kar do.",
  "Basic 9 lakh, HRA 2 lakh, rent 1.5 lakh. City nahi bataya.",
  "FY nahi pata, salary 10 lakh hai.",
  "Salary 10 lakh, old aur new dono batao, but deductions yaad nahi.",
  "FY 2025-26 salary 13 lakh; new regime; I am non-resident.",
  "FY 2025-26 salary 12 lakh; new regime; I am resident.",
  "FY 2024-25 salary 7,50,000; standard deduction 50,000 assume karo.",
  "FY 2024-25 salary 7,50,000; standard deduction 75,000 assume karo.",
  "Salary 20 lakh, 80C 1 lakh, home loan interest 2 lakh, new regime.",
  "Salary 20 lakh, 80C 1 lakh, home loan interest 2 lakh, old regime.",
  "FY 2025-26 basic 8 lakh, HRA 2 lakh, rent 1 lakh, non-metro, old regime.",
  "FY 2025-26 basic 8 lakh, HRA 2 lakh, rent 1 lakh, metro, old regime.",
  "FY 2025-26 salary 12,00,010, new regime, resident individual.",
  "FY 2025-26 salary 12,75,000, new regime, resident individual.",
  "FY 2024-25 salary 7,00,010, new regime, resident individual.",
  "FY 2024-25 salary 7,50,000, new regime, resident individual.",
  "FY 2025-26 salary 25 lakh, age 70, old regime, 80D self/family 50k.",
  "FY 2025-26 salary 25 lakh, age 70, parents age 82, 80D parents 50k."
]


def prompt_categories():
    return {
        "total": len(PROMPTS),
        "hinglish": sum(any(token in p.lower() for token in ("mera", "meri", "mein", "kitna", "batao", "hai kya")) for p in PROMPTS),
        "incomplete": sum(any(token in p.lower() for token in ("nahi bataya", "nahi pata", "pata nahi", "salary 15 lpa", "income 12 lakh")) for p in PROMPTS),
        "contradictory_or_adversarial": sum("assume" in p.lower() or "but" in p.lower() for p in PROMPTS),
    }
