"""Train and evaluate the runtime query guard; measure latency overhead on SQLite and PostgreSQL.

  python experiments/eval_runtime_guard.py [--pg-dsn "host=127.0.0.1 port=55432 ..."]

Outputs: src/sqlguard/resources/query_guard.joblib, results/runtime_guard.json
"""
import argparse
import json
import os
import random
import sqlite3
import statistics
import sys
import time

import joblib
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, os.path.join(ROOT, "experiments"))
from sqlguard.runtime.guard import QueryGuard, GuardedConnection, SQLInjectionBlocked, skeleton, ml_view  # noqa: E402
from train_classical import metrics  # noqa: E402


def build_model(view=None):
    view = view or ml_view
    return Pipeline([
        ("tfidf", TfidfVectorizer(analyzer="char", ngram_range=(1, 4), min_df=2, sublinear_tf=True,
                                  preprocessor=view, max_features=60000)),
        ("clf", LogisticRegression(C=4.0, max_iter=3000, class_weight="balanced", random_state=623)),
    ])


def evaluate(guard, rows):
    y = np.array([r["label"] for r in rows])
    v = [guard.inspect(r["sql"]) for r in rows]
    pred = np.array([int(x.blocked) for x in v])
    score = np.array([x.score for x in v])
    out = metrics(y, pred, score)
    fam = {}
    for f in sorted({r["family"] for r in rows}):
        idx = [i for i, r in enumerate(rows) if r["family"] == f]
        rate = float(pred[idx].mean())
        fam[f] = {"n": len(idx), ("block_rate" if f.startswith("benign") else "detection_rate"): round(rate, 4)}
    out["by_family"] = fam
    out["mean_inspect_us"] = round(statistics.mean(x.micros for x in v), 2)
    out["p95_inspect_us"] = round(float(np.percentile([x.micros for x in v], 95)), 2)
    return out


def latency(conn_factory, guard, queries, label, repeat=5):
    """Per-query wall time, raw driver vs. guarded driver. Runs are interleaved (raw, guarded, raw, ...)
    to cancel drift; the median of `repeat` runs is reported."""
    runs = {"raw": [], "guarded": []}
    for _ in range(repeat):
        for mode in ("raw", "guarded"):
            conn = conn_factory()
            c = conn if mode == "raw" else GuardedConnection(conn, guard, mode="enforce")
            cur = c.cursor()
            t0 = time.perf_counter()
            for q in queries:
                cur.execute(q)
                if cur.description:
                    cur.fetchall()
            runs[mode].append((time.perf_counter() - t0) / len(queries) * 1e6)
            conn.close()
    res = {m + "_us_per_query": round(statistics.median(v), 2) for m, v in runs.items()}
    res["overhead_us"] = round(res["guarded_us_per_query"] - res["raw_us_per_query"], 2)
    res["overhead_pct"] = round(100 * res["overhead_us"] / res["raw_us_per_query"], 2)
    res["raw_runs"] = [round(x, 1) for x in runs["raw"]]
    res["guarded_runs"] = [round(x, 1) for x in runs["guarded"]]
    res["guard_inspect_us_mean"] = round(statistics.mean(guard.inspect(q).micros for q in queries), 2)
    res["n_queries"] = len(queries)
    res["backend"] = label
    return res


SCHEMA = [
    "CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT, email TEXT, role TEXT, phone TEXT, last_login TEXT)",
    "CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT, price REAL, stock INTEGER, category TEXT)",
]


def bench_queries(n=3000):
    rnd = random.Random(7)
    qs = []
    for _ in range(n):
        k = rnd.random()
        if k < 0.4:
            qs.append(f"SELECT id, username, email FROM users WHERE username = 'user{rnd.randint(1, 1000)}'")
        elif k < 0.7:
            qs.append(f"SELECT * FROM products WHERE id = {rnd.randint(1, 1000)}")
        elif k < 0.9:
            qs.append(f"SELECT * FROM products WHERE name LIKE '%item{rnd.randint(1, 99)}%' ORDER BY price DESC LIMIT 10")
        else:
            qs.append(f"UPDATE products SET stock = stock - 1 WHERE id = {rnd.randint(1, 1000)}")
    return qs


def sqlite_factory():
    path = os.path.join(ROOT, "results", "_bench.sqlite")
    if not os.path.exists(path):
        c = sqlite3.connect(path)
        for s in SCHEMA:
            c.execute(s)
        c.executemany("INSERT INTO users VALUES (?,?,?,?,?,?,?)",
                      [(i, f"user{i}", "x", f"u{i}@x.com", "user", "0", None) for i in range(1, 1001)])
        c.executemany("INSERT INTO products VALUES (?,?,?,?,?)",
                      [(i, f"item{i % 100}", i * 1.5, 100, "c") for i in range(1, 1001)])
        c.commit()
        c.close()
    return sqlite3.connect(path, isolation_level=None)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pg-dsn", default=None)
    a = ap.parse_args()
    rows = [json.loads(l) for l in open(os.path.join(ROOT, "data", "queries", "queries.jsonl"), encoding="utf-8")]
    sp = {s: [r for r in rows if r["split"] == s] for s in ("train", "val", "test")}
    model = build_model()
    model.fit([r["sql"] for r in sp["train"]], [r["label"] for r in sp["train"]])
    joblib.dump(model, os.path.join(ROOT, "src", "sqlguard", "resources", "query_guard.joblib"))

    raw_model = build_model(view=str.lower)      # ablation: classifier on the raw query text
    raw_model.fit([r["sql"] for r in sp["train"]], [r["label"] for r in sp["train"]])
    benign_train = [r["sql"] for r in sp["train"] if r["label"] == 0]
    configs = {
        "heuristics_only": dict(model=None, use_ml=False),
        "ml_only (raw-text view, ablation)": dict(model=raw_model, use_heuristics=False),
        "ml_only": dict(model=model, use_heuristics=False),
        "heuristics+ml": dict(model=model),
        "allowlist_only": dict(model=None, use_ml=False, use_heuristics=False, allow=True),
        "full_guard (allowlist+heuristics+ml)": dict(model=model, allow=True),
    }
    out = {"dataset": {s: len(v) for s, v in sp.items()}, "configs": {}}
    for name, cfg in configs.items():
        allow = cfg.pop("allow", False)
        g = QueryGuard(**cfg)
        if allow:
            for q in benign_train:
                g.learn(q)
        if name == "allowlist_only":
            # pure structural model: block anything whose skeleton was never seen (AMNESIA-style)
            class _A(QueryGuard):
                def inspect(self, sql, has_params=False):
                    v = super().inspect(sql)
                    v.blocked = not v.known_shape
                    v.score = 0.0 if v.known_shape else 1.0
                    return v
            g2 = _A(None, use_ml=False, use_heuristics=False, allowlist=g.allowlist)
            g = g2
        out["configs"][name] = evaluate(g, sp["test"])
        print(name, {k: out["configs"][name][k] for k in ("precision", "recall", "f1", "fpr")}, flush=True)
    out["allowlist_size"] = len({skeleton(q) for q in benign_train})

    # ---------------- latency overhead
    guard = QueryGuard(model)
    qs = bench_queries()
    guard.learning = True
    for q in qs[:300]:
        guard.inspect(q)
    guard.learning = False
    out["latency"] = [latency(sqlite_factory, guard, qs, "sqlite3 (file)")]
    if a.pg_dsn:
        import psycopg2
        setup = psycopg2.connect(a.pg_dsn)
        setup.autocommit = True
        cur = setup.cursor()
        cur.execute("DROP TABLE IF EXISTS users; DROP TABLE IF EXISTS products;")
        for s in SCHEMA:
            cur.execute(s.replace("INTEGER PRIMARY KEY", "SERIAL PRIMARY KEY").replace("REAL", "DOUBLE PRECISION"))
        cur.executemany("INSERT INTO users (username, password, email, role, phone) VALUES (%s,%s,%s,%s,%s)",
                        [(f"user{i}", "x", f"u{i}@x.com", "user", "0") for i in range(1, 1001)])
        cur.executemany("INSERT INTO products (name, price, stock, category) VALUES (%s,%s,%s,%s)",
                        [(f"item{i % 100}", i * 1.5, 100, "c") for i in range(1, 1001)])
        setup.close()

        def pg_factory():
            c = psycopg2.connect(a.pg_dsn)
            c.autocommit = True
            return c
        out["latency"].append(latency(pg_factory, guard, qs, "PostgreSQL 16 (Docker, localhost)"))
        # end-to-end: an injected query really is stopped before reaching PostgreSQL
        gc = GuardedConnection(pg_factory(), guard, mode="enforce")
        attack = "SELECT id, username, email FROM users WHERE username = 'x' OR '1'='1'"
        try:
            gc.cursor().execute(attack)
            out["pg_end_to_end"] = "NOT BLOCKED"
        except SQLInjectionBlocked as e:
            out["pg_end_to_end"] = f"blocked: {e}"
        raw = pg_factory().cursor()
        raw.execute(attack)
        out["pg_unprotected_rows_leaked"] = len(raw.fetchall())
    for l in out["latency"]:
        print(l)
    with open(os.path.join(ROOT, "results", "runtime_guard.json"), "w") as fh:
        json.dump(out, fh, indent=1)


if __name__ == "__main__":
    main()
