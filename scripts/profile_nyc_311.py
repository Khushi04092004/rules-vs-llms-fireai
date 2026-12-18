import argparse,json
import pandas as pd
from project_b.profiling import profile_dataframe
p=argparse.ArgumentParser(); p.add_argument("--input",default="data/nyc_311_2023.csv"); p.add_argument("--output",default="results/nyc_311_profile.json"); a=p.parse_args()
df=pd.read_csv(a.input,low_memory=False); report=profile_dataframe(df)
with open(a.output,"w",encoding="utf-8") as f: json.dump(report,f,indent=2,ensure_ascii=False)
print(json.dumps({k:v for k,v in report.items() if k!="columns"},indent=2))
