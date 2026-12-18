"""Raw-data profiling with explicit, reproducible quality metrics."""
from __future__ import annotations
import pandas as pd
DATE_COLUMNS=("created_date","closed_date")
def profile_dataframe(df: pd.DataFrame) -> dict:
    lower={str(c).lower():c for c in df.columns}
    out={"rows":int(len(df)),"columns":int(len(df.columns)),"column_names":[str(c) for c in df.columns],"duplicate_rows":int(df.duplicated().sum()),"columns":{},"checks":{}}
    for col in df.columns:
        s=df[col]; out["columns"][str(col)]={"dtype":str(s.dtype),"null_count":int(s.isna().sum()),"null_rate":float(s.isna().mean()) if len(s) else 0.0,"distinct_non_null":int(s.nunique(dropna=True))}
    for key in DATE_COLUMNS:
        col=lower.get(key)
        if col:
            parsed=pd.to_datetime(df[col],errors="coerce",utc=True)
            out["checks"][f"{key}_unparseable"]=int((df[col].notna() & parsed.isna()).sum())
    created,closed=lower.get("created_date"),lower.get("closed_date")
    if created and closed:
        a=pd.to_datetime(df[created],errors="coerce",utc=True); b=pd.to_datetime(df[closed],errors="coerce",utc=True)
        out["checks"]["closed_before_created"]=int((a.notna() & b.notna() & (b<a)).sum())
    for key in ("latitude","longitude"):
        col=lower.get(key)
        if col:
            x=pd.to_numeric(df[col],errors="coerce"); bound=90 if key=="latitude" else 180
            out["checks"][f"{key}_out_of_range"]=int((x.abs()>bound).sum())
    return out
