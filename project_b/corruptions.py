"""Controlled corruption injector for the twelve assignment scenarios."""
from __future__ import annotations
import random
import pandas as pd

def inject_corruption(df: pd.DataFrame, corruption: str, seed: int = 7) -> pd.DataFrame:
    out = df.copy()
    rng = random.Random(seed)
    if out.empty:
        return out
    n = max(1, len(out)//20)
    idx = out.index[:n]
    cols = {c.lower():c for c in out.columns}
    def find(*names):
        return next((cols[x.lower()] for x in names if x.lower() in cols), None)
    created, closed = find("created_date"), find("closed_date")
    lat, lon = find("latitude"), find("longitude")
    descriptor, complaint = find("descriptor"), find("complaint_type")
    status, resolution = find("status"), find("resolution_description")
    if corruption == "renamed_column":
        out = out.rename(columns={out.columns[0]:out.columns[0]+"_renamed"})
    elif corruption == "dropped_column":
        out = out.drop(columns=[out.columns[0]])
    elif corruption == "numbers_as_strings":
        col = find("incident_zip","latitude","longitude")
        if col: out[col] = out[col].astype("string")
    elif corruption == "date_format_switch":
        if created:
            half = len(out)//2
            parsed = pd.to_datetime(out[created],errors="coerce")
            out.loc[out.index[:half],created] = parsed.iloc[:half].dt.strftime("%Y-%m-%d")
            out.loc[out.index[half:],created] = parsed.iloc[half:].dt.strftime("%m/%d/%Y")
    elif corruption == "lat_lon_swapped":
        if lat and lon: out.loc[idx,[lat,lon]] = out.loc[idx,[lon,lat]].to_numpy()
    elif corruption == "exact_duplicates":
        out = pd.concat([out,out.iloc[:n]],ignore_index=True)
    elif corruption == "near_duplicates":
        dup = out.iloc[:n].copy()
        if created: dup[created] = pd.to_datetime(dup[created],errors="coerce") + pd.Timedelta(minutes=2)
        if descriptor: dup[descriptor] = dup[descriptor].astype("string").fillna("") + " (updated)"
        out = pd.concat([out,dup],ignore_index=True)
    elif corruption == "null_spike":
        agency = find("agency")
        if agency:
            chosen = out[agency].dropna().iloc[0] if out[agency].notna().any() else None
            if chosen is not None:
                mask = out[agency] == chosen
                target = find("descriptor","resolution_description","incident_zip")
                if target: out.loc[mask,target] = pd.NA
    elif corruption == "closed_before_created":
        if created and closed:
            out.loc[idx,closed] = pd.to_datetime(out.loc[idx,created],errors="coerce") - pd.Timedelta(days=1)
    elif corruption == "zip_borough_mismatch":
        zipc, borough = find("incident_zip"), find("borough")
        if zipc and borough: out.loc[idx,zipc] = "00000"
    elif corruption == "complaint_descriptor_mismatch":
        if complaint and descriptor:
            out.loc[idx,descriptor] = "Unrelated synthetic descriptor"
    elif corruption == "resolution_status_contradiction":
        if resolution and status:
            out.loc[idx,resolution] = "This request remains unresolved and open."
            out.loc[idx,status] = "Closed"
    elif corruption == "pii_in_text":
        textcols = [c for c in (descriptor,resolution) if c]
        for col in textcols:
            out.loc[idx,col] = out.loc[idx,col].astype("string").fillna("") + " Contact 212-555-0100 test@example.com"
    else:
        raise ValueError(f"Unknown corruption type: {corruption}")
    return out
