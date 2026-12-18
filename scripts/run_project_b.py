"""Profile and run the hybrid quality pipeline on a local NYC 311 CSV."""
import argparse,json
from pathlib import Path
import pandas as pd
from project_b.profiling import profile_dataframe
from project_b.hybrid import run_hybrid
p=argparse.ArgumentParser(); p.add_argument("--input",required=True); p.add_argument("--llm",action="store_true"); p.add_argument("--output",default="results/project_b_run.json"); a=p.parse_args()
df=pd.read_csv(a.input,low_memory=False)
result={"profile":profile_dataframe(df),"hybrid":run_hybrid(df,use_llm=a.llm)}
Path(a.output).parent.mkdir(parents=True,exist_ok=True)
with open(a.output,"w",encoding="utf-8") as f: json.dump(result,f,indent=2,ensure_ascii=False,default=str)
print(f"Saved analysis to {a.output}")
