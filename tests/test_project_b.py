import pandas as pd
import pytest
from project_b.corruptions import CORRUPTION_TYPES,inject_corruption
from project_b.detectors import rule_detector,statistical_detector
from project_b.profiling import profile_dataframe
def sample():
 return pd.DataFrame({"unique_key":["1","2","3","4"],"created_date":["2023-01-01T10:00:00","2023-01-02T10:00:00","2023-01-03T10:00:00","2023-01-04T10:00:00"],"closed_date":["2023-01-02T10:00:00",None,"2023-01-04T10:00:00",None],"complaint_type":["Noise","Heat","Street Condition","Water"],"descriptor":["Loud music","No heat","Pothole","No water"],"status":["Closed","Open","Closed","Open"],"resolution_description":["Resolved","Pending","Fixed","Pending"],"latitude":[40.7,40.8,40.6,40.75],"longitude":[-73.9,-73.8,-73.7,-73.95],"incident_zip":["10001","10002","10003","10004"],"borough":["MANHATTAN"]*4,"agency":["NYPD","HPD","DOT","DEP"]})
def test_profile_counts_rows_and_duplicates():
 df=sample(); report=profile_dataframe(pd.concat([df,df.iloc[[0]]],ignore_index=True)); assert report["rows"]==5 and report["duplicate_rows"]==1
def test_injector_has_all_twelve_scenarios_and_is_deterministic():
 df=sample(); assert len(CORRUPTION_TYPES)==13
 for kind in CORRUPTION_TYPES:
  a=inject_corruption(df,kind,seed=3,rate=.25); b=inject_corruption(df,kind,seed=3,rate=.25)
  assert isinstance(a,pd.DataFrame) and a.equals(b)
def test_rules_find_temporal_and_pii_issues():
 df=sample(); df.loc[0,"closed_date"]="2022-12-31T00:00:00"; df.loc[1,"descriptor"]="Call 212-555-0100 test@example.com"
 found=set(rule_detector(df)["check"]); assert {"closed_before_created","possible_pii"}<=found
def test_statistics_find_duplicates_and_null_spike():
 df=pd.concat([sample(),sample().iloc[[0]]],ignore_index=True); df.loc[1:3,"descriptor"]=None
 found=set(statistical_detector(df)["check"]); assert {"exact_duplicate","high_null_rate"}<=found
def test_invalid_rate_rejected():
 with pytest.raises(ValueError): inject_corruption(sample(),"pii_in_text",rate=0)

def test_rules_detect_unparseable_dates():
 df=sample(); df.loc[2,"created_date"]="not-a-date"
 found=rule_detector(df)
 assert ((found["check"]=="date_parse_failure") & (found["row"]=="2")).any()
