from project_a.models import SalaryInput
from project_a.tax_engine import compare_regimes
import json
sample=SalaryInput(financial_year="2024-25",basic_salary=1200000)
print(json.dumps(compare_regimes(sample),indent=2))
