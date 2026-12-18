import argparse
from project_b.profiling import write_profile
p=argparse.ArgumentParser()
p.add_argument("--input",required=True)
p.add_argument("--output",default="outputs/project_b_profile.json")
a=p.parse_args()
print(write_profile(a.input,a.output))
