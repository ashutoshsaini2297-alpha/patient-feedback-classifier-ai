"""Transparent rule-based classifier for fictional patient feedback."""
import re
CATEGORIES = {
 "waiting_time": {"wait", "waiting", "queue", "delay", "late"},
 "staff_behaviour": {"staff", "nurse", "doctor", "rude", "kind", "polite"},
 "facility": {"clean", "dirty", "toilet", "washroom", "chair", "facility"},
 "billing": {"bill", "billing", "payment", "charge", "refund"},
}
def classify(text):
    words=set(re.findall(r"[a-z]+", text.lower()))
    scores={k:len(words & terms) for k,terms in CATEGORIES.items()}
    best=max(scores.values(), default=0)
    labels=[k for k,v in scores.items() if v==best and v>0]
    return {"category": labels[0] if len(labels)==1 else "uncertain", "scores": scores, "needs_human_review": len(labels)!=1}
if __name__ == "__main__":
    while True:
        s=input("Feedback (blank to exit): ")
        if not s: break
        print(classify(s))
