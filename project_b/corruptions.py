"""Controlled, seeded corruption injection for assignment scenarios."""
from __future__ import annotations
import random
import pandas as pd
CORRUPTION_TYPES=["renamed_column","dropped_column","numbers_as_strings","date_format_switch","lat_lon_swapped","exact_duplicates","near_duplicates","null_spike","closed_before_created","zip_borough_mismatch","complaint_descriptor_mismatch","resolution_status_contradiction","pii_in_text"]
def inject_corruption(df:pd.DataFrame,corruption:str,seed:int=7,rate:float=.05)->pd.DataFrame:
    if not 0<rate<=1: raise ValueError("rate must be in (0, 1]")
    if corruption not in CORRUPTION_TYPES: raise ValueError(f"Unknown corruption type: {corruption}")
    out=df.copy()
    if out.empty: return out
    rng=random.Random(seed); n=max(1,int(len(out)*rate)); idx=list(out.index[:n]); cols={str(c).lower():c for c in out.columns}
    def find(*names): return next((cols[x.lower()] for x in names if x.lower() in cols),None)
    created,closed=find("created_date"),find("closed_date"); lat,lon=find("latitude"),find("longitude")
    desc,complaint=find("descriptor"),find("complaint_type"); status,resolution=find("status"),find("resolution_description")
    if corruption=="renamed_column": out=out.rename(columns={out.columns[0]:str(out.columns[0])+"_renamed"})
    elif corruption=="dropped_column": out=out.drop(columns=[out.columns[0]])
    elif corruption=="numbers_as_strings":
        col=find("incident_zip","latitude","longitude")
        if col: out[col]=out[col].map(lambda x:str(x) if pd.notna(x) else x).astype("string")
    elif corruption=="date_format_switch" and created:
        parsed=pd.to_datetime(out[created],errors="coerce",utc=True); split=len(out)//2
        out.loc[out.index[:split],created]=parsed.iloc[:split].dt.strftime("%Y-%m-%d"); out.loc[out.index[split:],created]=parsed.iloc[split:].dt.strftime("%m/%d/%Y")
    elif corruption=="lat_lon_swapped" and lat and lon: out.loc[idx,[lat,lon]]=out.loc[idx,[lon,lat]].to_numpy()
    elif corruption=="exact_duplicates": out=pd.concat([out,out.loc[idx]],ignore_index=True)
    elif corruption=="near_duplicates":
        dup=out.loc[idx].copy()
        if created: dup[created]=pd.to_datetime(dup[created],errors="coerce",utc=True)+pd.Timedelta(minutes=2)
        if desc: dup[desc]=dup[desc].astype("string").fillna("")+" (updated)"
        out=pd.concat([out,dup],ignore_index=True)
    elif corruption=="null_spike":
        agency,target=find("agency"),find("descriptor","incident_zip","resolution_description")
        if agency and target:
            values=out[agency].dropna().unique()
            if len(values):
                chosen=rng.choice(list(values)); rows=out.index[out[agency]==chosen]; out.loc[rows[:max(1,int(len(rows)*rate))],target]=pd.NA
    elif corruption=="closed_before_created" and created and closed:\n        bad_dates=pd.to_datetime(out.loc[idx,created],errors="coerce",utc=True)-pd.Timedelta(days=1)\n        out.loc[idx,closed]=bad_dates.dt.strftime("%Y-%m-%dT%H:%M:%S%z").astype("string")
    elif corruption=="zip_borough_mismatch":
        zipc=find("incident_zip")
        if zipc: out.loc[idx,zipc]="00000"
    elif corruption=="complaint_descriptor_mismatch" and desc: out.loc[idx,desc]="Synthetic unrelated descriptor: quantum banana observatory"
    elif corruption=="resolution_status_contradiction" and resolution and status:
        out.loc[idx,resolution]="This request remains unresolved and is still open."; out.loc[idx,status]="Closed"
    elif corruption=="pii_in_text":
        target=desc or resolution
        if target: out.loc[idx,target]=out.loc[idx,target].astype("string").fillna("")+" Contact 212-555-0100 test@example.com"
    return out
