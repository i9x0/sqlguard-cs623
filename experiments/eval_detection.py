"""Main detection experiment (RQ1-RQ3).

Datasets
  A  synthetic test (in-distribution) and unseen-family split      (sample level)
  B  OWASP Benchmark v1.2, 504 SQLi test cases (Java)                (file level)
  C  vulpy + dvpwa + pygoat + DVNA, 46 SQL sinks (Python / JS)      (sink level)
Tools
  static, ML (TF-IDF LR, CodeBERT), hybrid (static+LR, static+CodeBERT),
  Bandit (B608, Python), Semgrep (registry rules: p/sql-injection, p/owasp-top-ten, p/<lang>),
  grep "manual keyword review" baseline.
Also: hybrid weight sweep, 5-fold domain-adaptation CV on Benchmark, timing.

Output: results/detection.json, results/tables/*.csv
"""
import csv
import json
import os
import re
import subprocess
import sys
import time
from collections import defaultdict

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, os.path.join(ROOT, "experiments"))
from sqlguard.engine import analyze_source, fuse          # noqa: E402
from sqlguard.ml import MLScorer, build_classical          # noqa: E402
from train_classical import metrics                        # noqa: E402

VENV = os.path.join(ROOT, ".venv", "Scripts")
EXT = {"python": ".py", "java": ".java", "javascript": ".js"}
W_DEFAULT = 0.5
WINDOW = (10, 2)     # a baseline finding matches a ground-truth sink if within [line-10, line+2]


def bench_score(m):
    return round(m["recall"] - m["fpr"], 4)


# ------------------------------------------------------------------ helpers
def sites_for(path_or_code, language, filename="<s>", is_code=False):
    code = path_or_code if is_code else open(path_or_code, encoding="utf-8", errors="replace").read()
    try:
        sites, _ = analyze_source(code, language, filename)
    except Exception:
        sites = []
    return sites


GREP_SINK = re.compile(r"\b(execute|executemany|executescript|executeQuery|executeUpdate|query|raw|prepareStatement|"
                       r"prepareCall|addBatch|createQuery|createNativeQuery|queryForList|queryForObject|all|run|exec)\s*\(")
GREP_DYN = re.compile(r"""\+|\bf["']|%\s*[(\w]|\.format\(|\$\{|String\.format""")
GREP_SQLSTR = re.compile(r"""["'`][^"'`]*\b(SELECT|INSERT|UPDATE|DELETE|FROM|WHERE)\b""", re.I)


def grep_lines(code):
    """Lines a reviewer grepping for 'SQL string + dynamic data' would flag."""
    out = []
    for i, ln in enumerate(code.splitlines(), 1):
        s = ln.strip()
        if s.startswith(("//", "#", "*")):
            continue
        if (GREP_SINK.search(ln) or GREP_SQLSTR.search(ln)) and GREP_DYN.search(ln) and GREP_SQLSTR.search(ln) or \
                (GREP_SINK.search(ln) and GREP_DYN.search(ln.split("(", 1)[-1])):
            out.append(i)
    return out


def run_timed(cmd, out_path):
    t0 = time.perf_counter()
    with open(out_path, "w", encoding="utf-8") as fh:
        subprocess.run(cmd, stdout=fh, stderr=subprocess.DEVNULL, cwd=ROOT)
    return round(time.perf_counter() - t0, 2)


def semgrep(paths, configs, out_path):
    cmd = [os.path.join(VENV, "semgrep"), "scan", "--metrics=off", "--json", "--quiet"]
    for c in configs:
        cmd += ["--config", c]
    secs = run_timed(cmd + paths, out_path)
    d = json.load(open(out_path, encoding="utf-8"))
    res = defaultdict(list)
    for r in d.get("results", []):
        cwe = json.dumps(r.get("extra", {}).get("metadata", {}).get("cwe", "")).lower()
        if "sql" in r["check_id"].lower() or "cwe-89" in cwe:
            res[os.path.normcase(os.path.abspath(os.path.join(ROOT, r["path"])))].append(r["start"]["line"])
    return res, secs


def bandit(paths, out_path):
    cmd = [os.path.join(VENV, "bandit"), "-r", *paths, "-f", "json", "-t", "B608", "-q"]
    secs = run_timed(cmd, out_path)
    try:
        d = json.load(open(out_path, encoding="utf-8"))
    except json.JSONDecodeError:
        d = {"results": []}
    res = defaultdict(list)
    for r in d.get("results", []):
        res[os.path.normcase(os.path.abspath(os.path.join(ROOT, r["filename"])))].append(r["line_number"])
    return res, secs


def near(lines, target):
    return any(target - WINDOW[0] <= l <= target + WINDOW[1] for l in lines)


# ------------------------------------------------------------------ main
def main():
    os.makedirs(os.path.join(ROOT, "results", "tables"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "results", "baselines"), exist_ok=True)
    lr = MLScorer("tfidf", os.path.join(ROOT, "models", "tfidf_lr.joblib"))
    cb = MLScorer("codebert", os.path.join(ROOT, "models", "codebert-sqli"))
    R = {"window": WINDOW, "w_default": W_DEFAULT}

    def score_sites(sites):
        dyn = [s for s in sites]
        if not dyn:
            return
        a = lr.score([s.slice_code for s in dyn])
        b = cb.score([s.slice_code for s in dyn])
        for s, x, y in zip(dyn, a, b):
            s._lr, s._cb = x, y

    def tool_scores(sites, w=W_DEFAULT):
        if not sites:
            return dict(static=0.0, ml_lr=0.0, ml_codebert=0.0, hybrid_lr=0.0, hybrid_codebert=0.0)
        return dict(
            static=max(s.static_score for s in sites),
            ml_lr=max(s._lr for s in sites),
            ml_codebert=max(s._cb for s in sites),
            hybrid_lr=max(fuse(s.static_score, s._lr, s.construction, w) for s in sites),
            hybrid_codebert=max(fuse(s.static_score, s._cb, s.construction, w) for s in sites),
        )

    # ============================================================ A: synthetic
    print("A: synthetic", flush=True)
    rows = [json.loads(l) for l in open(os.path.join(ROOT, "data", "synthetic", "synthetic_dataset.jsonl"), encoding="utf-8")]
    rows = [r for r in rows if r["split"] in ("test", "unseen")]
    fdir = os.path.join(ROOT, "data", "synthetic", "files")
    for r in rows:
        d = os.path.join(fdir, r["split"], r["language"])
        os.makedirs(d, exist_ok=True)
        p = os.path.join(d, r["id"] + EXT[r["language"]])
        r["path"] = os.path.normcase(os.path.abspath(p))
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(r["code"])
    t0 = time.perf_counter()
    for r in rows:
        r["sites"] = sites_for(r["code"], r["language"], is_code=True)
    static_secs = time.perf_counter() - t0
    allsites = [s for r in rows for s in r["sites"]]
    t0 = time.perf_counter(); lr_scores = lr.score([s.slice_code for s in allsites]); lr_secs = time.perf_counter() - t0
    t0 = time.perf_counter(); cb_scores = cb.score([s.slice_code for s in allsites]); cb_secs = time.perf_counter() - t0
    for s, x, y in zip(allsites, lr_scores, cb_scores):
        s._lr, s._cb = x, y
    sg, sg_secs = semgrep([os.path.join(fdir, "test"), os.path.join(fdir, "unseen")],
                          ["p/sql-injection", "p/owasp-top-ten", "p/python", "p/java", "p/javascript"],
                          os.path.join(ROOT, "results", "baselines", "semgrep_synthetic.json"))
    bd, bd_secs = bandit([os.path.join(fdir, "test", "python"), os.path.join(fdir, "unseen", "python")],
                         os.path.join(ROOT, "results", "baselines", "bandit_synthetic.json"))
    R["A_timing"] = {"n_samples": len(rows), "n_sinks": len(allsites), "static_s": round(static_secs, 2),
                     "lr_s": round(lr_secs, 2), "codebert_s": round(cb_secs, 2), "semgrep_s": sg_secs, "bandit_s": bd_secs}
    A = {}
    for split in ("test", "unseen"):
        for lang in ("all", "python", "java", "javascript"):
            sub = [r for r in rows if r["split"] == split and (lang == "all" or r["language"] == lang)]
            y = np.array([r["label"] for r in sub])
            scores = defaultdict(list)
            for r in sub:
                for k, v in tool_scores(r["sites"]).items():
                    scores[k].append(v)
                scores["semgrep"].append(float(bool(sg.get(r["path"]))))
                scores["grep_review"].append(float(bool(grep_lines(r["code"]))))
                if r["language"] == "python":
                    scores["bandit"].append(float(bool(bd.get(r["path"]))))
            for k, v in scores.items():
                if k == "bandit":
                    if lang not in ("all", "python"):
                        continue
                    yy = np.array([r["label"] for r in sub if r["language"] == "python"])
                else:
                    yy = y
                v = np.array(v)
                A[f"{split}|{lang}|{k}"] = metrics(yy, (v >= 0.5).astype(int), v)
    R["A"] = A

    # ============================================================ B: OWASP Benchmark
    print("B: OWASP Benchmark", flush=True)
    gt = list(csv.DictReader(open(os.path.join(ROOT, "data", "owasp_benchmark_sqli_ground_truth.csv"), encoding="utf-8")))
    base = os.path.join(ROOT, "external", "BenchmarkJava")
    t0 = time.perf_counter()
    loc = 0
    for g in gt:
        g["path"] = os.path.normcase(os.path.abspath(os.path.join(base, g["file"])))
        code = open(g["path"], encoding="utf-8").read()
        loc += code.count("\n") + 1
        g["code"] = code
        g["sites"] = sites_for(code, "java", g["path"], is_code=True)
    b_static_secs = time.perf_counter() - t0
    bsites = [s for g in gt for s in g["sites"]]
    t0 = time.perf_counter(); bl = lr.score([s.slice_code for s in bsites]); b_lr_secs = time.perf_counter() - t0
    t0 = time.perf_counter(); bc = cb.score([s.slice_code for s in bsites]); b_cb_secs = time.perf_counter() - t0
    for s, x, y in zip(bsites, bl, bc):
        s._lr, s._cb = x, y
    sgB, sgB_secs = semgrep([os.path.join(base, "src", "main", "java", "org", "owasp", "benchmark", "testcode")],
                            ["p/sql-injection", "p/owasp-top-ten", "p/java"],
                            os.path.join(ROOT, "results", "baselines", "semgrep_benchmark.json"))
    yB = np.array([int(g["label"]) for g in gt])
    scores = defaultdict(list)
    for g in gt:
        for k, v in tool_scores(g["sites"]).items():
            scores[k].append(v)
        scores["semgrep"].append(float(bool(sgB.get(g["path"]))))
        scores["grep_review"].append(float(bool(grep_lines(g["code"]))))
    B = {}
    for k, v in scores.items():
        v = np.array(v)
        m = metrics(yB, (v >= 0.5).astype(int), v)
        m["benchmark_score"] = bench_score(m)
        B[k] = m
    R["B"] = B
    R["B_timing"] = {"files": len(gt), "loc": loc, "static_s": round(b_static_secs, 2), "lr_s": round(b_lr_secs, 2),
                     "codebert_s": round(b_cb_secs, 2), "semgrep_s_all_2740_testcases": sgB_secs}
    # per sink-construction breakdown of static errors (for discussion)
    errs = defaultdict(lambda: [0, 0])
    for g, sv in zip(gt, scores["static"]):
        key = "TP" if (sv >= 0.5 and g["label"] == "1") else "FP" if sv >= 0.5 else "FN" if g["label"] == "1" else "TN"
        errs[g["sink"]][0 if key in ("TP", "TN") else 1] += 1
    R["B_static_by_sink"] = {k: {"correct": v[0], "wrong": v[1]} for k, v in errs.items()}

    # weight sweep
    sweep = {}
    for w in [round(x * 0.1, 1) for x in range(11)]:
        for kind in ("lr", "cb"):
            v = np.array([max([fuse(s.static_score, getattr(s, "_" + kind), s.construction, w) for s in g["sites"]] or [0])
                          for g in gt])
            m = metrics(yB, (v >= 0.5).astype(int), v)
            sweep[f"{kind}|{w}"] = {"f1": m["f1"], "tpr": m["recall"], "fpr": m["fpr"], "score": bench_score(m)}
    R["B_weight_sweep"] = sweep

    # 5-fold domain adaptation: LR trained on synthetic + 4/5 Benchmark slices
    print("B: domain-adaptation CV", flush=True)
    units = [json.loads(l) for l in open(os.path.join(ROOT, "data", "synthetic", "units.jsonl"), encoding="utf-8")]
    syn_X = [u["text"] for u in units if u["split"] == "train"]
    syn_y = [u["label"] for u in units if u["split"] == "train"]
    rng = np.random.RandomState(623)
    idx_pos = rng.permutation([i for i, g in enumerate(gt) if g["label"] == "1"])
    idx_neg = rng.permutation([i for i, g in enumerate(gt) if g["label"] == "0"])
    folds = [list(idx_pos[k::5]) + list(idx_neg[k::5]) for k in range(5)]
    cv_scores = {"ml_lr_adapted": np.zeros(len(gt)), "hybrid_lr_adapted": np.zeros(len(gt))}
    for k in range(5):
        test_idx = set(folds[k])
        trX, trY = list(syn_X), list(syn_y)
        for i, g in enumerate(gt):
            if i not in test_idx:
                for s in g["sites"]:
                    trX.append(s.slice_code)
                    trY.append(int(g["label"]))
        model = build_classical("lr")
        model.fit(trX, trY)
        for i in test_idx:
            ss = gt[i]["sites"]
            if not ss:
                continue
            p = model.predict_proba([s.slice_code for s in ss])[:, 1]
            cv_scores["ml_lr_adapted"][i] = p.max()
            cv_scores["hybrid_lr_adapted"][i] = max(fuse(s.static_score, float(pp), s.construction, W_DEFAULT)
                                                    for s, pp in zip(ss, p))
    if os.environ.get("SQLGUARD_CV_CODEBERT", "1") == "1":
        print("B: CodeBERT domain-adaptation CV (5 fine-tunes)", flush=True)
        from train_codebert import finetune, predict_texts
        import torch
        cv_scores["ml_codebert_adapted"] = np.zeros(len(gt))
        cv_scores["hybrid_codebert_adapted"] = np.zeros(len(gt))
        for k in range(5):
            test_idx = set(folds[k])
            items = [{"text": t, "label": l} for t, l in zip(syn_X, syn_y)]
            for i, g in enumerate(gt):
                if i not in test_idx:
                    items += [{"text": s.slice_code, "label": int(g["label"])} for s in g["sites"]]
            model, tok, dev = finetune(items)
            for i in test_idx:
                ss = gt[i]["sites"]
                if not ss:
                    continue
                p = predict_texts(model, tok, dev, [s.slice_code for s in ss])
                cv_scores["ml_codebert_adapted"][i] = p.max()
                cv_scores["hybrid_codebert_adapted"][i] = max(fuse(s.static_score, float(pp), s.construction, W_DEFAULT)
                                                              for s, pp in zip(ss, p))
            del model
            torch.cuda.empty_cache()
    for k, v in cv_scores.items():
        m = metrics(yB, (v >= 0.5).astype(int), v)
        m["benchmark_score"] = bench_score(m)
        R["B"][k + " (5-fold CV)"] = m

    # ============================================================ C: real applications
    print("C: real apps", flush=True)
    gtc = list(csv.DictReader(open(os.path.join(ROOT, "data", "realworld_ground_truth.csv"), encoding="utf-8")))
    files = {}
    for g in gtc:
        p = os.path.normcase(os.path.abspath(os.path.join(ROOT, "external", g["repo"], g["file"])))
        g["path"] = p
        if p not in files:
            lang = "python" if p.endswith(".py") else "javascript"
            files[p] = sites_for(p, lang, p)
    allc = [s for v in files.values() for s in v]
    a = lr.score([s.slice_code for s in allc]); b = cb.score([s.slice_code for s in allc])
    for s, x, y in zip(allc, a, b):
        s._lr, s._cb = x, y
    apps = [os.path.join(ROOT, "external", r) for r in ("vulpy", "dvpwa", "pygoat", "dvna")]
    sgC, sgC_secs = semgrep(apps, ["p/sql-injection", "p/owasp-top-ten", "p/python", "p/javascript"],
                            os.path.join(ROOT, "results", "baselines", "semgrep_apps.json"))
    bdC, bdC_secs = bandit(apps[:3], os.path.join(ROOT, "results", "baselines", "bandit_apps.json"))
    yC = np.array([int(g["label"]) for g in gtc])
    scores = defaultdict(list)
    per_row = []
    for g in gtc:
        line = int(g["line"])
        ss = [s for s in files[g["path"]] if abs(s.line - line) <= 2]
        ts = tool_scores(ss)
        for k, v in ts.items():
            scores[k].append(v)
        scores["semgrep"].append(float(near(sgC.get(g["path"], []), line)))
        code = open(g["path"], encoding="utf-8", errors="replace").read()
        scores["grep_review"].append(float(near(grep_lines(code), line)))
        if g["language"] == "python":
            scores["bandit"].append(float(near(bdC.get(g["path"], []), line)))
        per_row.append({"repo": g["repo"], "file": g["file"], "line": line, "label": int(g["label"]),
                        "matched_sites": len(ss), **{k: round(v, 3) for k, v in ts.items()}})
    C = {}
    for k, v in scores.items():
        yy = yC if k != "bandit" else np.array([int(g["label"]) for g in gtc if g["language"] == "python"])
        v = np.array(v)
        C[k] = metrics(yy, (v >= 0.5).astype(int), v)
    R["C"] = C
    R["C_rows"] = per_row
    R["C_unmatched_sqlguard_sites"] = sum(1 for p, ss in files.items() for s in ss
                                          if not any(abs(s.line - int(g["line"])) <= 2 for g in gtc if g["path"] == p))
    R["C_timing"] = {"semgrep_s": sgC_secs, "bandit_s": bdC_secs}

    with open(os.path.join(ROOT, "results", "detection.json"), "w") as fh:
        json.dump(R, fh, indent=1, default=float)
    # flat CSV tables
    for name in ("B", "C"):
        with open(os.path.join(ROOT, "results", "tables", f"detection_{name}.csv"), "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["tool", "n", "tp", "fp", "fn", "tn", "precision", "recall", "fpr", "f1", "benchmark_score"])
            for k, m in R[name].items():
                w.writerow([k, m["n"], m["tp"], m["fp"], m["fn"], m["tn"], m["precision"], m["recall"], m["fpr"], m["f1"],
                            m.get("benchmark_score", "")])
    with open(os.path.join(ROOT, "results", "tables", "detection_A.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["split", "language", "tool", "n", "precision", "recall", "fpr", "f1"])
        for k, m in R["A"].items():
            w.writerow(k.split("|") + [m["n"], m["precision"], m["recall"], m["fpr"], m["f1"]])
    print("done")


if __name__ == "__main__":
    main()
