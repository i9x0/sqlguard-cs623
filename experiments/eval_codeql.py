"""CodeQL baseline for the detection experiment.

Runs (optionally) and scores GitHub CodeQL on the same three datasets as
experiments/eval_detection.py, with the same protocol:

  A  synthetic test / unseen splits                         (sample level)
  B  OWASP Benchmark v1.2, 504 SQLi test cases (Java)         (file level, Benchmark score = TPR - FPR)
  C  vulpy + dvpwa + pygoat + DVNA, 46 SQL sinks            (sink level, window [line-10, line+2])

Only SQL-injection alerts are kept: the rule id mentions SQL injection or the
rule is tagged CWE-089.  Everything is analysed without building or running the
target code: Java uses build-mode=none, Python and JavaScript need no build.

Usage
  python experiments/eval_codeql.py          # score existing SARIF files (runs CodeQL for any that are missing)
  python experiments/eval_codeql.py --run    # re-create every database and re-run the analysis

Environment
  CODEQL         path to the codeql executable (default: codeql on PATH, else ~/tools/codeql/codeql)
  CODEQL_DB_DIR  where databases are written (default: ~/tools/codeql_dbs, outside the project)

Output: results/baselines/codeql_<corpus>.sarif, results/baselines/codeql_<corpus>.log,
        results/baselines/codeql_runs.json, results/codeql_eval.json, results/tables/codeql.csv
"""
import csv
import json
import os
import re
import shutil
import subprocess
import sys
import time
from collections import Counter, defaultdict
from urllib.parse import unquote

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, os.path.join(ROOT, "experiments"))
from train_classical import metrics                        # noqa: E402

BASE = os.path.join(ROOT, "results", "baselines")
SYN = os.path.join(ROOT, "data", "synthetic", "files")
EXT = {"python": ".py", "java": ".java", "javascript": ".js"}
WINDOW = (10, 2)     # same matching window as eval_detection.py
SUITE = "codeql/{lang}-queries:codeql-suites/{lang}-security-extended.qls"

# corpus -> (language, source root)
CORPORA = {
    "benchmark": ("java", os.path.join(ROOT, "external", "BenchmarkJava", "src", "main", "java")),
    "vulpy": ("python", os.path.join(ROOT, "external", "vulpy")),
    "dvpwa": ("python", os.path.join(ROOT, "external", "dvpwa")),
    "pygoat": ("python", os.path.join(ROOT, "external", "pygoat")),
    "dvna": ("javascript", os.path.join(ROOT, "external", "dvna")),
    "synthetic_python": ("python", SYN),
    "synthetic_java": ("java", SYN),
    "synthetic_javascript": ("javascript", SYN),
}
# Supplementary: the Java synthetic samples are bare methods without import statements, so
# JDBC / servlet types cannot be resolved.  This variant wraps each one in a class that imports
# java.sql, java.util and javax.servlet.http.  Reported separately from the main result.
WRAPPED_JAVA = "synthetic_java_wrapped"

# diagnostic queries used to count extracted files / extraction errors
DIAG = {
    "java": ("Diagnostics/SuccessfullyExtractedFiles.ql", "Diagnostics/ExtractionErrors.ql"),
    "python": ("Diagnostics/ExtractedFiles.ql", "Diagnostics/ExtractionWarnings.ql"),
    "javascript": ("Diagnostics/ExtractedFiles.ql", "Diagnostics/ExtractionErrors.ql"),
}
LOG_KEYS = re.compile(r"build-mode|build tool|JDK|Extract|extract|Successfully created|TRAP import complete|"
                      r"Finished writing|error|Error|warning|WARN|dependenc|Scanning|Interpreting|results\)", re.I)


# ------------------------------------------------------------------ CodeQL driver
def codeql_bin():
    exe = os.environ.get("CODEQL") or shutil.which("codeql")
    if not exe:
        home = os.path.join(os.path.expanduser("~"), "tools", "codeql")
        exe = os.path.join(home, "codeql.exe" if os.name == "nt" else "codeql")
    return exe


def db_dir():
    d = os.environ.get("CODEQL_DB_DIR", os.path.join(os.path.expanduser("~"), "tools", "codeql_dbs"))
    os.makedirs(d, exist_ok=True)
    return d


def run_logged(cmd, log):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8",
                       errors="replace")
    log.extend(l for l in p.stdout.splitlines() if LOG_KEYS.search(l) and "Invalid cookie header" not in l)
    if p.returncode != 0:
        log.append(f"[exit code {p.returncode}] " + " ".join(cmd))
        log.extend(p.stdout.splitlines()[-30:])
    return p.returncode


def query_rows(exe, db, ql, tmp):
    """Run one diagnostic query and return its rows (first column only)."""
    bq = os.path.join(tmp, "diag.bqrs")
    subprocess.run([exe, "query", "run", ql, "-d", db, "-o", bq, "--threads=0"],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    p = subprocess.run([exe, "bqrs", "decode", bq, "--format=csv"], stdout=subprocess.PIPE, text=True,
                       encoding="utf-8", errors="replace")
    rows = list(csv.reader(p.stdout.splitlines()))
    return [r[0] for r in rows[1:] if r]


def wrap_java_snippets(dest):
    """Copy the Java synthetic samples into dest, each wrapped in a class with common imports."""
    if os.path.isdir(dest):
        shutil.rmtree(dest)
    head = "import java.sql.*;\nimport java.util.*;\nimport javax.servlet.http.*;\n\npublic class "
    for split in ("test", "unseen"):
        src = os.path.join(SYN, split, "java")
        out = os.path.join(dest, split, "java")
        os.makedirs(out, exist_ok=True)
        for f in sorted(os.listdir(src)):
            code = open(os.path.join(src, f), encoding="utf-8").read()
            cls = "S_" + f[:-5].replace("-", "_")
            with open(os.path.join(out, cls + ".java"), "w", encoding="utf-8") as fh:
                fh.write(head + cls + " {\n" + code + "\n}\n")


def run_codeql(name, lang, src):
    exe = codeql_bin()
    db = os.path.join(db_dir(), name)
    sarif = os.path.join(BASE, f"codeql_{name}.sarif")
    log = [f"# corpus={name} language={lang} source_root={os.path.relpath(src, ROOT) if src.startswith(ROOT) else src}"]
    create = [exe, "database", "create", db, f"--language={lang}", f"--source-root={src}", "--overwrite",
              "--threads=0"]
    if lang == "java":
        create.append("--build-mode=none")
    analyze = [exe, "database", "analyze", db, SUITE.format(lang=lang), "--format=sarif-latest",
               f"--output={sarif}", "--threads=0", f"--sarif-category={name}"]
    log.append("$ " + " ".join(create))
    t0 = time.perf_counter()
    rc1 = run_logged(create, log)
    t1 = time.perf_counter()
    log.append("$ " + " ".join(analyze))
    rc2 = run_logged(analyze, log) if rc1 == 0 else -1
    t2 = time.perf_counter()
    ok_q, err_q = DIAG[lang]
    qdir = os.path.join(os.path.dirname(exe), "qlpacks", "codeql", f"{lang}-queries")
    qdir = os.path.join(qdir, sorted(os.listdir(qdir))[-1])
    extracted = query_rows(exe, db, os.path.join(qdir, ok_q), db_dir()) if rc1 == 0 else []
    errors = query_rows(exe, db, os.path.join(qdir, err_q), db_dir()) if rc1 == 0 else []
    with open(os.path.join(BASE, f"codeql_{name}.log"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(log) + "\n")
    return {"language": lang, "create_s": round(t1 - t0, 2), "analyze_s": round(t2 - t1, 2),
            "total_s": round(t2 - t0, 2), "create_rc": rc1, "analyze_rc": rc2,
            "extracted_files": len(extracted), "extraction_diagnostics": len(errors),
            "extracted_sample": extracted[:3], "diagnostic_sample": errors[:3]}


# ------------------------------------------------------------------ SARIF parsing
def is_sqli(rule_id, tags):
    rid = rule_id.lower()
    t = {x.lower() for x in tags}
    return "sql-injection" in rid or "sqlinjection" in rid or "sql" in rid.split("/")[-1] or \
        "external/cwe/cwe-089" in t or "cwe-89" in t or "cwe-089" in t


def sqli_alerts(sarif_path, src_root):
    """{normalised absolute path: [lines]} for SQL-injection alerts, plus a per-rule count."""
    d = json.load(open(sarif_path, encoding="utf-8"))
    res = defaultdict(list)
    per_rule = Counter()
    all_rules = Counter()
    for run in d.get("runs", []):
        tags = {}
        comps = [run["tool"]["driver"]] + run["tool"].get("extensions", [])
        for c in comps:
            for r in c.get("rules", []):
                tags[r["id"]] = r.get("properties", {}).get("tags", [])
        for r in run.get("results", []):
            rid = r.get("ruleId") or r.get("rule", {}).get("id", "")
            all_rules[rid] += 1
            if not is_sqli(rid, tags.get(rid, [])):
                continue
            loc = r["locations"][0]["physicalLocation"]
            uri = unquote(loc["artifactLocation"]["uri"])
            p = os.path.normcase(os.path.abspath(os.path.join(src_root, uri)))
            res[p].append(loc.get("region", {}).get("startLine", 0))
            per_rule[rid] += 1
    return res, dict(per_rule), dict(all_rules)


def near(lines, target):
    return any(target - WINDOW[0] <= l <= target + WINDOW[1] for l in lines)


def m_of(y, v):
    v = np.array(v, dtype=float)
    return metrics(np.array(y), (v >= 0.5).astype(int), v)


# ------------------------------------------------------------------ main
def main():
    force = "--run" in sys.argv
    os.makedirs(os.path.join(ROOT, "results", "tables"), exist_ok=True)
    os.makedirs(BASE, exist_ok=True)
    runs_path = os.path.join(BASE, "codeql_runs.json")
    runs = json.load(open(runs_path, encoding="utf-8")) if os.path.exists(runs_path) else {}
    corpora = dict(CORPORA)
    corpora[WRAPPED_JAVA] = ("java", os.path.join(db_dir(), "_src_" + WRAPPED_JAVA))
    for name, (lang, src) in corpora.items():
        if force or name not in runs or not os.path.exists(os.path.join(BASE, f"codeql_{name}.sarif")):
            if name == WRAPPED_JAVA:
                wrap_java_snippets(src)
            print(f"codeql: {name}", flush=True)
            runs[name] = run_codeql(name, lang, src)
            print("   ", {k: runs[name][k] for k in ("create_s", "analyze_s", "extracted_files",
                                                      "extraction_diagnostics")}, flush=True)
            with open(runs_path, "w", encoding="utf-8") as fh:
                json.dump(runs, fh, indent=1)
    p = subprocess.run([codeql_bin(), "version", "--format=terse"], stdout=subprocess.PIPE, text=True)
    R = {"codeql_version": p.stdout.strip(), "window": WINDOW,
         "suites": {lang: SUITE.format(lang=lang) for lang in EXT}, "runs": runs, "alerts_by_rule": {}}
    alerts = {}
    for name, (lang, src) in corpora.items():
        alerts[name], R["alerts_by_rule"][name], all_rules = sqli_alerts(os.path.join(BASE, f"codeql_{name}.sarif"), src)
        R["runs"][name]["all_alerts"] = sum(all_rules.values())

    # ============================================================ A: synthetic
    rows = [json.loads(l) for l in open(os.path.join(ROOT, "data", "synthetic", "synthetic_dataset.jsonl"), encoding="utf-8")]
    rows = [r for r in rows if r["split"] in ("test", "unseen")]
    for r in rows:
        r["path"] = os.path.normcase(os.path.abspath(os.path.join(SYN, r["split"], r["language"], r["id"] + EXT[r["language"]])))
        r["hit"] = float(bool(alerts["synthetic_" + r["language"]].get(r["path"])))
        if r["language"] == "java":
            cls = "S_" + r["id"].replace("-", "_") + ".java"
            wp = os.path.normcase(os.path.abspath(os.path.join(corpora[WRAPPED_JAVA][1], r["split"], "java", cls)))
            r["hit_wrapped"] = float(bool(alerts[WRAPPED_JAVA].get(wp)))
    A = {}
    for split in ("test", "unseen"):
        for lang in ("all", "python", "java", "javascript"):
            sub = [r for r in rows if r["split"] == split and (lang == "all" or r["language"] == lang)]
            A[f"{split}|{lang}|codeql"] = m_of([r["label"] for r in sub], [r["hit"] for r in sub])
            if lang in ("all", "java"):
                A[f"{split}|{lang}|codeql_java_wrapped"] = m_of(
                    [r["label"] for r in sub], [r.get("hit_wrapped", r["hit"]) for r in sub])
    R["A"] = A

    # ============================================================ B: OWASP Benchmark
    gt = list(csv.DictReader(open(os.path.join(ROOT, "data", "owasp_benchmark_sqli_ground_truth.csv"), encoding="utf-8")))
    base = os.path.join(ROOT, "external", "BenchmarkJava")
    yB, vB, vB_taint = [], [], []
    by_rule_B = Counter()
    for g in gt:
        path = os.path.normcase(os.path.abspath(os.path.join(base, g["file"])))
        yB.append(int(g["label"]))
        vB.append(float(bool(alerts["benchmark"].get(path))))
    # per-query breakdown on the 504 test files: which rule fired in each file
    sar = json.load(open(os.path.join(BASE, "codeql_benchmark.sarif"), encoding="utf-8"))
    rules_in_file = defaultdict(set)
    for run in sar["runs"]:
        for r in run.get("results", []):
            loc = unquote(r["locations"][0]["physicalLocation"]["artifactLocation"]["uri"])
            rules_in_file[os.path.normcase(os.path.abspath(os.path.join(CORPORA["benchmark"][1], loc)))].add(r["ruleId"])
    for g in gt:
        path = os.path.normcase(os.path.abspath(os.path.join(base, g["file"])))
        vB_taint.append(float("java/sql-injection" in rules_in_file.get(path, ())))
        for rid in rules_in_file.get(path, ()):
            if rid in R["alerts_by_rule"]["benchmark"]:
                by_rule_B[(rid, "TP" if g["label"] == "1" else "FP")] += 1
    B = {}
    for k, v in (("codeql", vB), ("codeql_taint_only", vB_taint)):
        m = m_of(yB, v)
        m["benchmark_score"] = round(m["recall"] - m["fpr"], 4)
        B[k] = m
    R["B"] = B
    R["B_files_flagged_by_rule"] = {f"{rid}|{kind}": n for (rid, kind), n in sorted(by_rule_B.items())}

    # ============================================================ C: real applications
    gtc = list(csv.DictReader(open(os.path.join(ROOT, "data", "realworld_ground_truth.csv"), encoding="utf-8")))
    yC, vC, per_row = [], [], []
    for g in gtc:
        path = os.path.normcase(os.path.abspath(os.path.join(ROOT, "external", g["repo"], g["file"])))
        line = int(g["line"])
        hits = alerts[g["repo"]].get(path, [])
        yC.append(int(g["label"]))
        vC.append(float(near(hits, line)))
        per_row.append({"repo": g["repo"], "file": g["file"], "line": line, "label": int(g["label"]),
                        "codeql": int(near(hits, line)),
                        "alert_lines": sorted(l for l in hits if line - WINDOW[0] <= l <= line + WINDOW[1])})
    C = {"codeql": m_of(yC, vC)}
    for repo in ("vulpy", "dvpwa", "pygoat", "dvna"):
        idx = [i for i, g in enumerate(gtc) if g["repo"] == repo]
        C[f"codeql|{repo}"] = m_of([yC[i] for i in idx], [vC[i] for i in idx])
    R["C"] = C
    R["C_rows"] = per_row
    unmatched = []
    for repo in ("vulpy", "dvpwa", "pygoat", "dvna"):
        for path, lines in alerts[repo].items():
            for l in lines:
                if not any(os.path.normcase(os.path.abspath(os.path.join(ROOT, "external", g["repo"], g["file"]))) == path
                           and near([l], int(g["line"])) for g in gtc):
                    unmatched.append({"repo": repo, "file": os.path.relpath(path, os.path.join(ROOT, "external", repo)),
                                      "line": l})
    R["C_unmatched_alerts"] = unmatched

    # timing summary
    R["timing"] = {
        "A_synthetic_s": round(sum(runs[n]["total_s"] for n in ("synthetic_python", "synthetic_java", "synthetic_javascript")), 2),
        "B_benchmark_s": runs["benchmark"]["total_s"],
        "C_apps_s": round(sum(runs[n]["total_s"] for n in ("vulpy", "dvpwa", "pygoat", "dvna")), 2),
        "per_corpus": {n: {k: runs[n][k] for k in ("create_s", "analyze_s", "total_s")} for n in runs},
    }

    with open(os.path.join(ROOT, "results", "codeql_eval.json"), "w", encoding="utf-8") as fh:
        json.dump(R, fh, indent=1, default=float)
    with open(os.path.join(ROOT, "results", "tables", "codeql.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["dataset", "split", "language", "tool", "n", "tp", "fp", "fn", "tn", "precision", "recall", "fpr",
                    "f1", "benchmark_score"])
        for k, m in R["A"].items():
            split, lang, tool = k.split("|")
            w.writerow(["A_synthetic", split, lang, tool, m["n"], m["tp"], m["fp"], m["fn"], m["tn"], m["precision"],
                        m["recall"], m["fpr"], m["f1"], ""])
        for k, m in R["B"].items():
            w.writerow(["B_owasp_benchmark", "", "java", k, m["n"], m["tp"], m["fp"], m["fn"], m["tn"], m["precision"],
                        m["recall"], m["fpr"], m["f1"], m["benchmark_score"]])
        for k, m in R["C"].items():
            tool, _, repo = k.partition("|")
            w.writerow(["C_realworld", repo or "all", "python+javascript", tool, m["n"], m["tp"], m["fp"], m["fn"],
                        m["tn"], m["precision"], m["recall"], m["fpr"], m["f1"], ""])
    print(json.dumps({"B": R["B"], "C": R["C"]["codeql"],
                      "A": {k: (v["precision"], v["recall"], v["f1"]) for k, v in R["A"].items()},
                      "timing": R["timing"]}, indent=1))
    print("done")


if __name__ == "__main__":
    main()
