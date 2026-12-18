"""Train and evaluate everything.  Usage:  python train.py"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report, f1_score
from sklearn.model_selection import train_test_split

from nyaya.classifier import QueryClassifier
from nyaya.survival import WeibullAFT, concordance_index, kaplan_meier, km_median
from nyaya.synth_data import CATEGORIES, generate_cases, generate_queries
from tests.handwritten_queries import HANDWRITTEN

ROOT = Path(__file__).resolve().parent


def _pooled_median(model, df):
    """Median of the model's population-average survival curve (comparable to Kaplan-Meier)."""
    times = np.arange(0, 241) * 0.5
    mean_s = model.survival(df, times).mean(axis=0)
    below = np.where(mean_s <= 0.5)[0]
    return float(times[below[0]]) if len(below) else float("nan")


def run_training(verbose=True):
    (ROOT / "models").mkdir(exist_ok=True)
    (ROOT / "data").mkdir(exist_ok=True)
    metrics = {}

    # ---------------- classifier
    q = generate_queries()
    q.to_csv(ROOT / "data" / "queries.csv", index=False)
    X_tr, X_te, y_tr, y_te = train_test_split(q["text"], q["category"], test_size=0.2,
                                              random_state=1, stratify=q["category"])
    clf = QueryClassifier().fit(X_tr, y_tr)
    pred = clf.pipe.predict(X_te)
    metrics["classifier_synthetic_split"] = {"accuracy": accuracy_score(y_te, pred),
                                              "macro_f1": f1_score(y_te, pred, average="macro")}
    # honest test: unseen, hand-written phrasings (not generated from the training templates)
    hw_x = [t for t, _ in HANDWRITTEN]
    hw_y = [c for _, c in HANDWRITTEN]
    hw_pred = clf.pipe.predict(hw_x)
    metrics["classifier_handwritten"] = {"n": len(hw_x), "accuracy": accuracy_score(hw_y, hw_pred),
                                          "macro_f1": f1_score(hw_y, hw_pred, average="macro")}
    # final classifier trained on everything
    clf = QueryClassifier().fit(q["text"], q["category"])
    clf.save(ROOT / "models" / "classifier.joblib")

    # ---------------- survival
    cases = generate_cases()
    cases.to_csv(ROOT / "data" / "cases.csv", index=False)
    tr, te = train_test_split(cases, test_size=0.25, random_state=2)
    sv = WeibullAFT().fit(tr)
    c_idx = concordance_index(sv.median(te), te["duration_months"].values, te["resolved"].values)
    # calibration: model median vs Kaplan-Meier median, per case type (default-feature rows)
    rows = []
    for cat in CATEGORIES:
        sub = tr[tr.case_type == cat]
        rows.append({"case_type": cat,
                     "km_median": km_median(sub["duration_months"].values, sub["resolved"].values),
                     "model_pooled_median": _pooled_median(sv, sub)})
    calib = pd.DataFrame(rows)
    metrics["survival"] = {
        "c_index_test": c_idx, "weibull_shape": sv.shape, "converged": sv.converged_,
        "pct_cases_still_pending_censored": float(1 - cases["resolved"].mean()),
    }
    sv_final = WeibullAFT().fit(cases)
    sv_final.save(ROOT / "models" / "survival.joblib")
    calib.to_csv(ROOT / "data" / "calibration.csv", index=False)

    (ROOT / "models" / "metrics.json").write_text(json.dumps(metrics, indent=2))
    if verbose:
        print(json.dumps(metrics, indent=2))
        print("\nHand-written test report:")
        print(classification_report(hw_y, hw_pred, zero_division=0))
        print("Calibration (months):")
        print(calib.round(1).to_string(index=False))
    return metrics


if __name__ == "__main__":
    run_training()
