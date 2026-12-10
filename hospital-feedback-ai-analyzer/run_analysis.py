from pathlib import Path
from src.analyzer import run_pipeline
ROOT = Path(__file__).resolve().parent
if __name__ == "__main__":
    out = run_pipeline(ROOT/"data"/"hospital_feedback_raw.csv", ROOT/"outputs")
    print("Analysis complete. Generated files:")
    for p in sorted(out.iterdir()):
        if p.is_file() and p.name != ".gitkeep": print("-", p.name)
