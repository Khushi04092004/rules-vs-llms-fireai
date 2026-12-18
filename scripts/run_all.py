import subprocess,sys
subprocess.run([sys.executable,"-m","pytest"],check=True)
subprocess.run([sys.executable,"scripts/run_project_a.py"],check=True)
print("Project B requires the assignment's NYC 311 CSV; run scripts/run_project_b.py --input <csv>.")
