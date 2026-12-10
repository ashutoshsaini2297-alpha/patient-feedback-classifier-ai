from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

REQUIRED = {"Feedback_ID", "Department", "Star_Rating", "Wait_Time_Mins", "Patient_Comment"}
NEGATIVE = {"slow", "delay", "delayed", "long", "crowded", "confusing", "out of stock", "overwhelmed", "not cooling", "queue", "waited"}
POSITIVE = {"smooth", "polite", "great", "fast", "helpful", "clean", "caring", "accurate", "spotless", "supportive", "good", "timely", "hygienic"}

def load_feedback(path):
    df = pd.read_csv(path)
    missing = REQUIRED - set(df.columns)
    if missing: raise ValueError(f"Missing required columns: {sorted(missing)}")
    if df[list(REQUIRED)].isnull().any().any(): raise ValueError("Required fields cannot be missing")
    if not df.Star_Rating.between(1, 5).all(): raise ValueError("Star_Rating must be between 1 and 5")
    if (df.Wait_Time_Mins < 0).any(): raise ValueError("Wait_Time_Mins cannot be negative")
    if (df.Department.astype(str).str.strip() == "").any(): raise ValueError("Department cannot be blank")
    return df.copy()

def classify_sentiment(rating, comment):
    text = str(comment).casefold()
    neg = sum(term in text for term in NEGATIVE)
    pos = sum(term in text for term in POSITIVE)
    if rating <= 2 or neg > pos: return "Negative"
    if rating >= 4 and pos >= neg: return "Positive"
    return "Neutral"

def analyze_feedback(df):
    out = df.copy()
    out["AI_Sentiment"] = [classify_sentiment(r, c) for r, c in zip(out.Star_Rating, out.Patient_Comment)]
    summary = out.groupby("Department", as_index=False).agg(
        Avg_Rating=("Star_Rating", "mean"), Avg_Wait_Mins=("Wait_Time_Mins", "mean"),
        Negative_Reviews=("AI_Sentiment", lambda s: (s == "Negative").sum()),
        Total_Reviews=("Feedback_ID", "count"))
    summary["Avg_Rating"] = summary.Avg_Rating.round(2)
    summary["Avg_Wait_Mins"] = summary.Avg_Wait_Mins.round(1)
    summary["Negative_Share_Pct"] = (summary.Negative_Reviews / summary.Total_Reviews * 100).round(1)
    summary["Priority_Status"] = summary.Avg_Rating.apply(lambda x: "REVIEW" if x < 2.8 else ("MONITOR" if x < 3.8 else "RELATIVELY STRONG"))
    return out, summary.sort_values(["Avg_Rating", "Total_Reviews"], ascending=[True, False])

def create_charts(analyzed, summary, outdir):
    outdir = Path(outdir); outdir.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.barh(summary.Department, summary.Avg_Rating)
    ax.set(xlabel="Average patient rating (1–5)", title="Synthetic feedback: average rating by department", xlim=(0, 5.5))
    ax.grid(axis="x", alpha=.25); fig.tight_layout()
    fig.savefig(outdir / "chart1_department_ratings.png", dpi=300); plt.close(fig)
    fig, ax = plt.subplots(figsize=(8.5, 5))
    for sentiment, group in analyzed.groupby("AI_Sentiment"):
        ax.scatter(group.Wait_Time_Mins, group.Star_Rating, label=sentiment, alpha=.8)
    ax.set(xlabel="Reported waiting time (minutes)", ylabel="Star rating (1–5)", title="Synthetic feedback: waiting time and rating (descriptive)")
    ax.legend(title="Heuristic sentiment"); ax.grid(True, alpha=.25); fig.tight_layout()
    fig.savefig(outdir / "chart2_waittime_vs_rating.png", dpi=300); plt.close(fig)

def build_report(analyzed, summary):
    neg_share = (analyzed.AI_Sentiment == "Negative").mean() * 100
    lines = ["HOSPITAL PATIENT FEEDBACK & SERVICE BOTTLENECK ANALYSIS",
      "DATA STATUS: SYNTHETIC TEACHING DATA — NOT REAL PATIENT FEEDBACK",
      f"Records analyzed: {len(analyzed)}", f"Overall heuristic negative share: {neg_share:.1f}%", "",
      "DEPARTMENT SUMMARY (sorted by average rating)"]
    for r in summary.itertuples(index=False):
        lines.append(f"- {r.Department}: mean rating {r.Avg_Rating}/5; mean wait {r.Avg_Wait_Mins} min; negative {r.Negative_Reviews}/{r.Total_Reviews}; status {r.Priority_Status}")
    lines += ["", "MANAGEMENT REVIEW QUESTIONS (NOT AUTOMATIC PRESCRIPTIONS)",
      "- Billing & Discharge: map discharge-order-to-final-bill and payer-clearance timestamps.",
      "- OPD & Reception: compare appointment, arrival, token and consultation-start times.",
      "- Pharmacy & Lab: review peak-hour queue and stock-out logs.",
      "- Nursing & Ward: review call-bell response times by shift.", "",
      "INTERPRETATION LIMITS", "- Sentiment is a keyword/rating heuristic, not a trained model.",
      "- Small synthetic samples cannot represent hospital-wide performance.",
      "- The waiting-time plot is descriptive and does not establish causation.",
      "- Validate patterns with governed operational data and human review."]
    return "\n".join(lines) + "\n"

def run_pipeline(input_csv, output_dir):
    raw = load_feedback(input_csv); analyzed, summary = analyze_feedback(raw)
    out = Path(output_dir); out.mkdir(parents=True, exist_ok=True)
    analyzed.to_csv(out / "hospital_feedback_analyzed.csv", index=False)
    summary.to_csv(out / "department_summary.csv", index=False)
    (out / "notebooklm_hospital_feedback_report.txt").write_text(build_report(analyzed, summary), encoding="utf-8")
    create_charts(analyzed, summary, out)
    return out
