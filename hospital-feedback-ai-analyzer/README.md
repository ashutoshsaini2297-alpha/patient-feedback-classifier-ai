# Hospital Patient Feedback & Service Bottleneck Analyzer

An end-to-end **synthetic-data** project for hospital operations. It validates feedback records, applies a transparent keyword/rating sentiment baseline, summarizes department-level experience indicators, creates two charts, and generates a NotebookLM-ready management brief.

## Run
`python -m pip install -r requirements.txt`
`python run_analysis.py`
`python -m pytest -q`

The pipeline writes analyzed feedback CSV, department summary CSV, two PNG charts and a text report to `outputs/`.

## Dataset and method
The included CSV contains 20 **fictional** feedback examples across five departments. Sentiment is a deterministic heuristic using star ratings and positive/negative keywords; it is not a trained NLP model.

## Academic interpretation
The department summary ranks operational areas for review and reports sample size alongside averages. The waiting-time scatter plot is descriptive and does not establish causation. Small synthetic samples cannot support hospital-wide conclusions.

## Governance
Use only de-identified, authorised data for any future real-world evaluation. Do not commit patient identifiers, confidential hospital documents or credentials. Human review is required. Do not use this tool for clinical decisions, staff appraisal or patient-level decisions.
