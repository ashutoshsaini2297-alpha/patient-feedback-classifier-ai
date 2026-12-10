from pathlib import Path
import pandas as pd
import pytest
from src.analyzer import load_feedback, classify_sentiment, analyze_feedback, run_pipeline
ROOT = Path(__file__).resolve().parents[1]

def test_sample_data_and_five_departments():
    df = load_feedback(ROOT/"data"/"hospital_feedback_raw.csv")
    assert len(df) == 20
    _, summary = analyze_feedback(df)
    assert len(summary) == 5
    assert summary.Total_Reviews.sum() == 20

def test_rating_validation(tmp_path):
    df = pd.read_csv(ROOT/"data"/"hospital_feedback_raw.csv"); df.loc[0, "Star_Rating"] = 6
    p = tmp_path/"bad.csv"; df.to_csv(p, index=False)
    with pytest.raises(ValueError, match="between 1 and 5"): load_feedback(p)

def test_wait_validation(tmp_path):
    df = pd.read_csv(ROOT/"data"/"hospital_feedback_raw.csv"); df.loc[0, "Wait_Time_Mins"] = -1
    p = tmp_path/"bad.csv"; df.to_csv(p, index=False)
    with pytest.raises(ValueError, match="negative"): load_feedback(p)

def test_sentiment_rules():
    assert classify_sentiment(1, "very slow and delayed") == "Negative"
    assert classify_sentiment(5, "polite and helpful") == "Positive"
    assert classify_sentiment(3, "ordinary visit") == "Neutral"

def test_pipeline_outputs(tmp_path):
    out = run_pipeline(ROOT/"data"/"hospital_feedback_raw.csv", tmp_path)
    expected = ["hospital_feedback_analyzed.csv", "department_summary.csv", "notebooklm_hospital_feedback_report.txt", "chart1_department_ratings.png", "chart2_waittime_vs_rating.png"]
    assert all((out/name).exists() and (out/name).stat().st_size > 0 for name in expected)
    report = (out/"notebooklm_hospital_feedback_report.txt").read_text()
    assert "SYNTHETIC TEACHING DATA" in report
    assert "does not establish causation" in report
