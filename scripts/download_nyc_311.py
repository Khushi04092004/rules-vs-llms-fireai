"""Stream the official NYC Open Data 2023 extract to CSV without retaining it all in RAM."""
import argparse,csv,time
from pathlib import Path
import requests
URL="https://data.cityofnewyork.us/resource/erm2-nwe9.json"
START="2023-01-01T00:00:00"; END="2024-01-01T00:00:00"
def download(output="data/nyc_311_2023.csv",page_size=10000,pause=.15):
    path=Path(output); path.parent.mkdir(parents=True,exist_ok=True); offset=total=0; writer=None
    with requests.Session() as session,path.open("w",newline="",encoding="utf-8") as handle:
        while True:
            params={"$where":f"created_date >= '{START}' AND created_date < '{END}'","$limit":page_size,"$offset":offset,"$order":"unique_key"}
            response=session.get(URL,params=params,timeout=120); response.raise_for_status(); batch=response.json()
            if not batch: break
            if writer is None:
                fields=sorted({k for row in batch for k in row}); writer=csv.DictWriter(handle,fieldnames=fields,extrasaction="ignore"); writer.writeheader()
            writer.writerows(batch); total+=len(batch); offset+=len(batch); print(f"Written {total:,} rows",flush=True)
            if len(batch)<page_size: break
            time.sleep(pause)
    if not total: raise RuntimeError("API returned no rows; verify network and retry.")
    print(f"Saved {total:,} rows to {path}"); return total
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--output",default="data/nyc_311_2023.csv"); p.add_argument("--page-size",type=int,default=10000); a=p.parse_args(); download(a.output,a.page_size)
