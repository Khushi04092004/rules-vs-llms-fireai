"""Streaming-friendly profile of NYC 311 CSV exports."""
from __future__ import annotations
import json
from pathlib import Path
import pandas as pd

def profile_csv(path: str, chunksize: int = 100_000) -> dict:
    rows, nulls, dtypes, duplicates = 0, {}, {}, 0
    sample = []
    for chunk in pd.read_csv(path, chunksize=chunksize, low_memory=False):
        rows += len(chunk)
        for col in chunk.columns:
            nulls[col] = nulls.get(col, 0) + int(chunk[col].isna().sum())
            dtypes[col] = str(chunk[col].dtype)
        duplicates += int(chunk.duplicated().sum())
        if len(sample) < 5:
            sample.extend(chunk.head(5-len(sample)).astype(str).to_dict("records"))
    return {"rows":rows,"columns":dtypes,
            "null_counts":nulls,
            "null_rates":{k:(v/rows if rows else 0) for k,v in nulls.items()},
            "within_chunk_exact_duplicates":duplicates,"sample_rows":sample}

def write_profile(path: str, output: str) -> dict:
    result = profile_csv(path)
    Path(output).parent.mkdir(parents=True,exist_ok=True)
    Path(output).write_text(json.dumps(result,indent=2,default=str))
    return result
