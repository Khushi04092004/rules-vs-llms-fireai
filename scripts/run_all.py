"""Single entry point: tests, Project A deterministic run, and Project B when data is present."""
from pathlib import Path
import subprocess,sys
subprocess.run([sys.executable,"-m","pytest"],check=True)
subprocess.run([sys.executable,"scripts/run_project_a.py"],check=True)
data=Path("data/nyc_311_2023.csv")
if not data.exists():
    print("NYC 311 CSV not found. Download it with: python scripts/download_nyc_311.py")
    print("Project B was not run; no synthetic result is substituted for the real dataset.")
else:
    subprocess.run([sys.executable,"scripts/profile_nyc_311.py","--input",str(data)],check=True)
    subprocess.run([sys.executable,"scripts/run_project_b.py","--input",str(data)],check=True)
