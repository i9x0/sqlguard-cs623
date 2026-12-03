"""Train the classical ML models (TF-IDF + LR / SVM / RF) on synthetic slices.

Outputs:
  src/sqlguard/resources/tfidf_lr.joblib   (default model shipped with the tool)
  models/tfidf_{lr,svm,rf}.joblib, models/tfidf_lr_snippet.joblib (raw-snippet ablation)
  results/ml_synthetic.json
"""
import json
import os
import sys
import time

import joblib
import numpy as np
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score, roc_auc_score

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
from sqlguard.ml import build_classical  # noqa: E402


def metrics(y, p, prob):
    out = {"n": int(len(y)), "accuracy": accuracy_score(y, p), "precision": precision_score(y, p, zero_division=0),
           "recall": recall_score(y, p, zero_division=0), "f1": f1_score(y, p, zero_division=0)}
    try:
        out["auc"] = roc_auc_score(y, prob)
    except ValueError:
        out["auc"] = None
    tp = int(((p == 1) & (y == 1)).sum()); fp = int(((p == 1) & (y == 0)).sum())
    fn = int(((p == 0) & (y == 1)).sum()); tn = int(((p == 0) & (y == 0)).sum())
    out.update(tp=tp, fp=fp, fn=fn, tn=tn, fpr=fp / max(fp + tn, 1), fnr=fn / max(fn + tp, 1))
    return {k: (round(v, 4) if isinstance(v, float) else v) for k, v in out.items()}


def main():
    units = [json.loads(l) for l in open(os.path.join(ROOT, "data", "synthetic", "units.jsonl"), encoding="utf-8")]
    split = {s: [u for u in units if u["split"] == s] for s in ("train", "val", "test", "unseen")}
    os.makedirs(os.path.join(ROOT, "models"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
    results = {}
    for field, tag in (("text", ""), ("code", "_snippet")):
        kinds = ("lr", "svm", "rf") if field == "text" else ("lr",)
        for kind in kinds:
            name = f"tfidf_{kind}{tag}"
            model = build_classical(kind)
            Xtr = [u[field] for u in split["train"]]
            ytr = np.array([u["label"] for u in split["train"]])
            t0 = time.perf_counter()
            model.fit(Xtr, ytr)
            train_s = time.perf_counter() - t0
            res = {"train_seconds": round(train_s, 2)}
            for s in ("val", "test", "unseen"):
                X = [u[field] for u in split[s]]
                y = np.array([u["label"] for u in split[s]])
                t0 = time.perf_counter()
                prob = model.predict_proba(X)[:, 1]
                dt = time.perf_counter() - t0
                res[s] = metrics(y, (prob >= 0.5).astype(int), prob)
                res[s]["ms_per_sample"] = round(1000 * dt / max(len(X), 1), 4)
                for lang in ("python", "java", "javascript"):
                    idx = [i for i, u in enumerate(split[s]) if u["language"] == lang]
                    if idx:
                        res[s][lang] = metrics(y[idx], (prob[idx] >= 0.5).astype(int), prob[idx])
            results[name] = res
            joblib.dump(model, os.path.join(ROOT, "models", f"{name}.joblib"))
            print(name, "test F1", res["test"]["f1"], "unseen F1", res["unseen"]["f1"], "train s", res["train_seconds"])
    joblib.dump(joblib.load(os.path.join(ROOT, "models", "tfidf_lr.joblib")),
                os.path.join(ROOT, "src", "sqlguard", "resources", "tfidf_lr.joblib"))
    # static analyzer alone on the same units
    st = {}
    for s in ("val", "test", "unseen"):
        y = np.array([u["label"] for u in split[s]])
        prob = np.array([u["static_score"] for u in split[s]])
        st[s] = metrics(y, (prob >= 0.5).astype(int), prob)
    results["static_only"] = st
    with open(os.path.join(ROOT, "results", "ml_synthetic.json"), "w") as fh:
        json.dump(results, fh, indent=1)


if __name__ == "__main__":
    main()
