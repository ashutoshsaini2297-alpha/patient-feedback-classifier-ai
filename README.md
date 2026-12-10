# Patient Feedback Classifier and Service Bottleneck Analyzer

**Course:** Prompt Engineering, AI & ML for Healthcare Managers | MBA Healthcare Management  
**Purpose:** Explore how patient-experience feedback can be organised into operational themes for management review.

## Two demonstrations
1. `demo.py`: a transparent rule-based theme classifier for waiting time, staff behaviour, facilities and billing. Ambiguous matches are flagged for human review.
2. [Hospital Feedback Analyzer](./hospital-feedback-ai-analyzer/): a synthetic end-to-end pipeline with sentiment heuristics, department summaries, charts, NotebookLM-ready report and automated tests.

## Run the classifier
```bash
python demo.py
```

## Run the end-to-end analyzer
```bash
cd hospital-feedback-ai-analyzer
python -m pip install -r requirements.txt
python run_analysis.py
python -m pytest -q
```

## Academic evaluation still required
The rules are baselines, not trained machine-learning models. Build a human-labelled evaluation set, document annotation guidance, report class-wise precision/recall/F1 and confusion matrix, inspect errors by department/language, and compare with a simple TF-IDF baseline before claiming classifier performance.

## Governance
The bundled feedback is fictional. Use only authorised, de-identified data for any future study. Do not use sentiment or theme labels for staff appraisal, clinical triage, or individual patient decisions. Human review is required.
