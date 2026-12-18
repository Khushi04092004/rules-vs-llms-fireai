"""Cheap row-level rules + batch statistics; LLM is opt-in and restricted to flagged samples."""
from .detectors import rule_detector,statistical_detector,gemini_review
def run_hybrid(df,*,use_llm:bool=False,llm_sample_size:int=25):
    rules=rule_detector(df); stats=statistical_detector(df)
    result={"rules":rules.to_dict("records"),"statistics":stats.to_dict("records"),"llm_status":"not_requested","llm_findings":[]}
    if use_llm:
        indices=set()
        for item in result["rules"]:
            if item.get("row") is not None:
                try: indices.add(int(item["row"]))
                except (TypeError,ValueError): pass
        candidates=df.loc[sorted(indices)] if indices else df.head(llm_sample_size)
        result["llm_findings"]=gemini_review(candidates.head(llm_sample_size).reset_index().to_dict("records"))
        result["llm_status"]="completed"
    return result
