"""Hybrid orchestration: deterministic checks first, statistics by batch, LLM optional."""
from .detectors import rule_detector, statistical_detector

def run_hybrid(df):
    return {"rules":rule_detector(df).to_dict("records"),
            "statistics":statistical_detector(df).to_dict("records"),
            "llm_status":"not_requested"}
