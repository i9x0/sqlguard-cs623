# SQLGuard: evaluation datasets and result summary

This file summarizes every experiment behind the CS623 paper. It was compiled on 2026-11-26 from the result files in `results/` and the dataset files in `data/`. All metric values are **copied from the JSON/CSV files as written by the experiment scripts** (rounded to 4 decimals by those scripts). Nothing was re-run to produce these numbers. A value computed while writing this summary (a sum, a median, a difference) is marked *(derived)*.

Source files: `results/detection.json`, `results/tables/detection_{A,B,C}.csv`, `results/ml_synthetic.json`, `results/codebert_synthetic.json`, `results/autofix.json`, `results/autofix_examples.md`, `results/runtime_guard.json`, `data/synthetic/stats.json`, `data/realworld_corpus_summary.md`, `external/SOURCES.md`. Flat copies: `results/tables/autofix.csv` and `results/tables/runtime_guard.csv` (written from the JSON for this summary).

**Conventions.** The positive class is *vulnerable* (code) or *attack* (runtime query). A score of 0.5 or more counts as a positive prediction for every tool. FPR = FP / (FP + TN). Recall = TPR = TP / (TP + FN). Benchmark score = TPR − FPR (the OWASP Benchmark/Youden form, computed by `bench_score()` in `experiments/eval_detection.py`). AUC uses the continuous score; for the binary baselines (Semgrep, Bandit, grep) the score is 0/1, so their AUC equals balanced accuracy. Hybrid = gated fusion `w_static * static + (1 - w_static) * ml`, except that sinks whose SQL is constant or parameterized keep the static score (`fuse()` in `src/sqlguard/engine.py`); the default weight is w_static = 0.5.

Tools: `static` = SQLGuard's AST/data-flow front-end alone. `ml_lr` = TF-IDF + logistic regression on the sink slice. `ml_codebert` = fine-tuned CodeBERT on the sink slice. `hybrid_*` = fusion of static + that model. `semgrep` = Semgrep registry rules (`p/sql-injection`, `p/owasp-top-ten`, `p/<language>`). `bandit` = Bandit B608 (Python only). `grep_review` = a 'manual keyword review' baseline: a line that contains a SQL keyword string or a DB sink plus a dynamic string operator (`+`, f-string, `%`, `.format`, `${}`, `String.format`).

## 0. Key numbers at a glance

| Experiment | Configuration | Result (copied) |
|---|---|---|
| RQ1 synthetic, test split (990 samples) | static / hybrids / ML | F1 1.0 for all five SQLGuard variants |
| RQ1 synthetic, unseen families (1,200) | hybrid_lr | F1 0.9237, FPR 0.2479 |
| RQ1 synthetic, unseen families (1,200) | semgrep | F1 0.2721, recall 0.1667 |
| RQ2 OWASP Benchmark (504) | static | TPR 0.9338, FPR 0.1121, score 0.8217 |
| RQ2 OWASP Benchmark (504) | hybrid_codebert_adapted (5-fold CV) | TPR 0.9265, FPR 0.0129, score 0.9136 |
| RQ2 OWASP Benchmark (504) | semgrep | TPR 0.8603, FPR 0.6164, score 0.2439 |
| RQ3 real apps (46 sinks, 6 vulnerable) | hybrid_lr | TP 6, FP 1, FN 0, F1 0.9231 |
| RQ4 auto-fix, exploit validation (12 cases) | fixed code | 19 of 33 attacks succeeded before, 0 after; benign results 39/39 equal *(sums derived)* |
| RQ4 auto-fix, OWASP true cases (272) | static rescan | 243 fixes, 11 flagged sinks left, all 272 files parse |
| RQ5 runtime guard (2,364 test queries) | full_guard | recall 1.0, FPR 0.0329, F1 0.9829 |
| RQ5 latency, PostgreSQL 16 | median of 5 interleaved runs | 826.68 → 872.87 µs/query (+5.59 %) |

## 1. Datasets

Full field-level descriptions and regeneration commands are in `data/README.md`.

### 1.1 Synthetic code corpus (`data/synthetic/`)

7,800 labelled functions from 65 templates (patterns): Python 29, Java 19, JavaScript 17. Each pattern has 120 samples. Ten patterns are held out completely and form the `unseen` split. The other 55 are split 70/15/15 per pattern into train/val/test. Counts from `data/synthetic/stats.json`:

| Language | Label | train | val | test | unseen |
|---|---|---|---|---|---|
| python | vulnerable (1) | 1092 | 234 | 234 | 240 |
| python | safe (0) | 1008 | 216 | 216 | 240 |
| java | vulnerable (1) | 672 | 144 | 144 | 240 |
| java | safe (0) | 672 | 144 | 144 | 120 |
| javascript | vulnerable (1) | 588 | 126 | 126 | 240 |
| javascript | safe (0) | 588 | 126 | 126 | 120 |
| **all** |  | 4620 | 990 | 990 | 1200 |

Held-out (unseen) patterns: `java_batch` (vuln), `java_hql` (vuln), `java_safe_jpa` (safe), `js_builder` (vuln), `js_knex_raw` (vuln), `js_safe_knex` (safe), `py_pandas` (vuln), `py_safe_in_list` (safe), `py_safe_isdigit` (safe), `py_second_order` (vuln).

Derived files: `units.jsonl` (7,800 sink-level slices, one per sample, used to train/evaluate the ML models) and `files/{test,unseen}/<language>/` (2,190 source files: the 990 test + 1,200 unseen samples written out so that Semgrep and Bandit can scan them).

### 1.2 OWASP Benchmark v1.2, SQLi category (`data/owasp_benchmark_sqli_ground_truth.csv`)

504 Java servlet test cases, one SQL sink each: **272 true** (real vulnerability) and **232 false** (trap). Labels are copied from the official `expectedresults-1.2.csv`. Sink mix (from `data/realworld_corpus_summary.md`):

| Sink | true | false |
|---|---|---|
| Connection.prepareStatement | 49 | 48 |
| Connection.prepareCall | 31 | 26 |
| Statement.execute | 38 | 33 |
| Statement.executeUpdate | 42 | 28 |
| Statement.executeQuery | 6 | 7 |
| Statement.addBatch | 11 | 13 |
| JdbcTemplate.queryForObject | 24 | 28 |
| JdbcTemplate.batchUpdate | 20 | 19 |
| JdbcTemplate.queryForList | 10 | 9 |
| JdbcTemplate.query | 11 | 5 |
| JdbcTemplate.execute | 8 | 8 |
| JdbcTemplate.queryForMap | 11 | 4 |
| JdbcTemplate.queryForRowSet | 11 | 4 |

### 1.3 Real-application corpus (`data/realworld_ground_truth.csv`)

46 raw-SQL sinks in four intentionally vulnerable teaching apps, labelled by hand from the data flow (from `data/realworld_corpus_summary.md`):

| Repo | Language / driver | Sink rows | Vulnerable (1) | Safe (0) |
|---|---|---|---|---|
| vulpy (bad/ + good/) | Python, sqlite3 | 30 | 3 | 27 |
| dvpwa | Python, aiopg / PostgreSQL | 12 | 1 | 11 |
| pygoat (Flask SQLi lab) | Python, sqlite3 | 3 | 1 | 2 |
| dvna | JavaScript, Sequelize raw query | 1 | 1 | 0 |
| **total** |  | 46 | 6 | 40 |

### 1.4 Runtime query corpus (`data/queries/queries.jsonl`)

4,807 SQL statements generated from 36 application templates plus 12 'new feature' templates (48 template ids in the file). Counted with a small script over the file (the split sizes equal `dataset` in `results/runtime_guard.json`: train 2095, val 348, test 2364):

| Family | Label | train | val | test | total |
|---|---|---|---|---|---|
| benign | benign (0) | 1041 | 180 | 501 | 1722 |
| benign_escaped_payload | benign (0) | 0 | 0 | 311 | 311 |
| benign_new_shape | benign (0) | 0 | 0 | 403 | 403 |
| boolean_blind | attack (1) | 180 | 20 | 95 | 295 |
| comment | attack (1) | 174 | 32 | 89 | 295 |
| error_based | attack (1) | 0 | 0 | 294 | 294 |
| obfuscated | attack (1) | 0 | 0 | 298 | 298 |
| stacked | attack (1) | 159 | 30 | 110 | 299 |
| tautology | attack (1) | 184 | 26 | 88 | 298 |
| time_blind | attack (1) | 180 | 28 | 89 | 297 |
| union | attack (1) | 177 | 32 | 86 | 295 |
| **total** |  | 2095 | 348 | 2364 | 4807 |

Test split: 1,215 benign + 1,149 attacks. Four families appear **only in the test split**: the attack families `error_based` and `obfuscated` (held out from ML training), `benign_new_shape` (12 query shapes never seen in learning) and `benign_escaped_payload` (benign queries whose *data* is a correctly escaped attack string).

### 1.5 External repositories (`external/`, see `external/SOURCES.md`)

| Repo | Upstream | Commit | Licence |
|---|---|---|---|
| BenchmarkJava | github.com/OWASP-Benchmark/BenchmarkJava | `10dfcc54` | GPL-2.0 |
| vulpy | github.com/fportantier/vulpy | `5249cc8b` | MIT |
| dvpwa | github.com/anxolerd/dvpwa | `4a8f4a43` | MIT-style |
| pygoat | github.com/adeyosemanputra/pygoat | `2aa4cc14` | MIT |
| dvna | github.com/appsecco/dvna | `9ba473ad` | MIT |

All five are shallow clones fetched 2026-11-26. They are read as text only and were never built or executed. PostgreSQL for RQ5 is the `postgres:16-alpine` Docker image (digest in `external/SOURCES.md`).

*How produced:* `experiments/gen_synthetic_dataset.py` (synthetic corpus + `stats.json`, seed 623), `experiments/build_units.py` (`units.jsonl`), `experiments/eval_detection.py` (writes `files/`), `experiments/gen_query_dataset.py` (query corpus, seed 2026). The two ground-truth CSVs were built once by the corpus-building step recorded in `docs/DEVELOPMENT_LOG.md` (2026-11-26). Their labels come from `expectedresults-1.2.csv` (OWASP) and from manual data-flow reading (real apps). No script for them is kept in `experiments/`.

## 2. RQ1: Detection on synthetic code (in-distribution test vs. unseen families)

### 2.1 Evaluation script, all languages (`detection.json` → `A`, also `results/tables/detection_A.csv`)

Sample level: a sample is predicted vulnerable if the maximum score over its SQL sinks is ≥ 0.5 (SQLGuard), or if the baseline reports any finding in the file. A sample with no raw-SQL sink (e.g. ORM / query-builder code) scores 0. Bandit covers only the Python samples (n = 450 test, 480 unseen).

**test split**

| Tool | n | TP | FP | FN | TN | Precision | Recall (TPR) | FPR | F1 | AUC |
|---|---|---|---|---|---|---|---|---|---|---|
| static | 990 | 504 | 0 | 0 | 486 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| ml_lr | 990 | 504 | 0 | 0 | 486 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| ml_codebert | 990 | 504 | 0 | 0 | 486 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| hybrid_lr | 990 | 504 | 0 | 0 | 486 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| hybrid_codebert | 990 | 504 | 0 | 0 | 486 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| semgrep | 990 | 203 | 35 | 301 | 451 | 0.8529 | 0.4028 | 0.072 | 0.5472 | 0.6654 |
| grep_review | 990 | 468 | 277 | 36 | 209 | 0.6282 | 0.9286 | 0.57 | 0.7494 | 0.6793 |
| bandit | 450 | 198 | 72 | 36 | 144 | 0.7333 | 0.8462 | 0.3333 | 0.7857 | 0.7564 |

**unseen split**

| Tool | n | TP | FP | FN | TN | Precision | Recall (TPR) | FPR | F1 | AUC |
|---|---|---|---|---|---|---|---|---|---|---|
| static | 1200 | 720 | 0 | 0 | 480 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| ml_lr | 1200 | 720 | 210 | 0 | 270 | 0.7742 | 1.0 | 0.4375 | 0.8727 | 0.9782 |
| ml_codebert | 1200 | 720 | 127 | 0 | 353 | 0.8501 | 1.0 | 0.2646 | 0.919 | 0.9602 |
| hybrid_lr | 1200 | 720 | 119 | 0 | 361 | 0.8582 | 1.0 | 0.2479 | 0.9237 | 1.0 |
| hybrid_codebert | 1200 | 720 | 126 | 0 | 354 | 0.8511 | 1.0 | 0.2625 | 0.9195 | 1.0 |
| semgrep | 1200 | 120 | 42 | 600 | 438 | 0.7407 | 0.1667 | 0.0875 | 0.2721 | 0.5396 |
| grep_review | 1200 | 600 | 240 | 120 | 240 | 0.7143 | 0.8333 | 0.5 | 0.7692 | 0.6667 |
| bandit | 480 | 240 | 240 | 0 | 0 | 0.5 | 1.0 | 1.0 | 0.6667 | 0.5 |

### 2.2 Evaluation script, per language

**test split**

| Language | Tool | n | TP | FP | FN | TN | Precision | Recall (TPR) | FPR | F1 | AUC |
|---|---|---|---|---|---|---|---|---|---|---|---|
| python | static | 450 | 234 | 0 | 0 | 216 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| python | ml_lr | 450 | 234 | 0 | 0 | 216 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| python | ml_codebert | 450 | 234 | 0 | 0 | 216 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| python | hybrid_lr | 450 | 234 | 0 | 0 | 216 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| python | hybrid_codebert | 450 | 234 | 0 | 0 | 216 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| python | semgrep | 450 | 78 | 17 | 156 | 199 | 0.8211 | 0.3333 | 0.0787 | 0.4742 | 0.6273 |
| python | grep_review | 450 | 216 | 151 | 18 | 65 | 0.5886 | 0.9231 | 0.6991 | 0.7188 | 0.612 |
| python | bandit | 450 | 198 | 72 | 36 | 144 | 0.7333 | 0.8462 | 0.3333 | 0.7857 | 0.7564 |
| java | static | 288 | 144 | 0 | 0 | 144 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| java | ml_lr | 288 | 144 | 0 | 0 | 144 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| java | ml_codebert | 288 | 144 | 0 | 0 | 144 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| java | hybrid_lr | 288 | 144 | 0 | 0 | 144 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| java | hybrid_codebert | 288 | 144 | 0 | 0 | 144 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| java | semgrep | 288 | 114 | 18 | 30 | 126 | 0.8636 | 0.7917 | 0.125 | 0.8261 | 0.8333 |
| java | grep_review | 288 | 126 | 72 | 18 | 72 | 0.6364 | 0.875 | 0.5 | 0.7368 | 0.6875 |
| javascript | static | 252 | 126 | 0 | 0 | 126 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| javascript | ml_lr | 252 | 126 | 0 | 0 | 126 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| javascript | ml_codebert | 252 | 126 | 0 | 0 | 126 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| javascript | hybrid_lr | 252 | 126 | 0 | 0 | 126 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| javascript | hybrid_codebert | 252 | 126 | 0 | 0 | 126 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| javascript | semgrep | 252 | 11 | 0 | 115 | 126 | 1.0 | 0.0873 | 0.0 | 0.1606 | 0.5437 |
| javascript | grep_review | 252 | 126 | 54 | 0 | 72 | 0.7 | 1.0 | 0.4286 | 0.8235 | 0.7857 |

**unseen split**

| Language | Tool | n | TP | FP | FN | TN | Precision | Recall (TPR) | FPR | F1 | AUC |
|---|---|---|---|---|---|---|---|---|---|---|---|
| python | static | 480 | 240 | 0 | 0 | 240 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| python | ml_lr | 480 | 240 | 210 | 0 | 30 | 0.5333 | 1.0 | 0.875 | 0.6957 | 0.8709 |
| python | ml_codebert | 480 | 240 | 127 | 0 | 113 | 0.654 | 1.0 | 0.5292 | 0.7908 | 0.8674 |
| python | hybrid_lr | 480 | 240 | 119 | 0 | 121 | 0.6685 | 1.0 | 0.4958 | 0.8013 | 1.0 |
| python | hybrid_codebert | 480 | 240 | 126 | 0 | 114 | 0.6557 | 1.0 | 0.525 | 0.7921 | 1.0 |
| python | semgrep | 480 | 0 | 42 | 240 | 198 | 0.0 | 0.0 | 0.175 | 0.0 | 0.4125 |
| python | grep_review | 480 | 240 | 240 | 0 | 0 | 0.5 | 1.0 | 1.0 | 0.6667 | 0.5 |
| python | bandit | 480 | 240 | 240 | 0 | 0 | 0.5 | 1.0 | 1.0 | 0.6667 | 0.5 |
| java | static | 360 | 240 | 0 | 0 | 120 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| java | ml_lr | 360 | 240 | 0 | 0 | 120 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| java | ml_codebert | 360 | 240 | 0 | 0 | 120 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| java | hybrid_lr | 360 | 240 | 0 | 0 | 120 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| java | hybrid_codebert | 360 | 240 | 0 | 0 | 120 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| java | semgrep | 360 | 120 | 0 | 120 | 120 | 1.0 | 0.5 | 0.0 | 0.6667 | 0.75 |
| java | grep_review | 360 | 240 | 0 | 0 | 120 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| javascript | static | 360 | 240 | 0 | 0 | 120 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| javascript | ml_lr | 360 | 240 | 0 | 0 | 120 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| javascript | ml_codebert | 360 | 240 | 0 | 0 | 120 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| javascript | hybrid_lr | 360 | 240 | 0 | 0 | 120 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| javascript | hybrid_codebert | 360 | 240 | 0 | 0 | 120 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 |
| javascript | semgrep | 360 | 0 | 0 | 240 | 120 | 0.0 | 0.0 | 0.0 | 0.0 | 0.5 |
| javascript | grep_review | 360 | 120 | 0 | 120 | 120 | 1.0 | 0.5 | 0.0 | 0.6667 | 0.75 |

### 2.3 Model training results on sink slices (`ml_synthetic.json`, `codebert_synthetic.json`)

Unit level: one slice per sample (`units.jsonl`; the highest-risk sink, or the whole snippet when the sample has no raw-SQL sink). `tfidf_lr_snippet` is the ablation trained on whole snippets instead of slices. `static_only` is the analyzer's `static_score` on the same units.

| Model | Split | n | TP | FP | FN | TN | Precision | Recall (TPR) | FPR | F1 | AUC | ms / sample |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tfidf_lr | val | 990 | 504 | 0 | 0 | 486 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 | 0.2352 |
| tfidf_lr | test | 990 | 504 | 0 | 0 | 486 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 | 0.2342 |
| tfidf_lr | unseen | 1200 | 720 | 290 | 0 | 190 | 0.7129 | 1.0 | 0.6042 | 0.8324 | 0.9781 | 0.2456 |
| tfidf_svm | val | 990 | 504 | 0 | 0 | 486 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 | 0.2366 |
| tfidf_svm | test | 990 | 504 | 0 | 0 | 486 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 | 0.2365 |
| tfidf_svm | unseen | 1200 | 720 | 254 | 0 | 226 | 0.7392 | 1.0 | 0.5292 | 0.8501 | 0.9394 | 0.243 |
| tfidf_rf | val | 990 | 504 | 0 | 0 | 486 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 | 0.333 |
| tfidf_rf | test | 990 | 504 | 0 | 0 | 486 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 | 0.3349 |
| tfidf_rf | unseen | 1200 | 654 | 322 | 66 | 158 | 0.6701 | 0.9083 | 0.6708 | 0.7712 | 0.8938 | 0.3313 |
| tfidf_lr_snippet | val | 990 | 504 | 0 | 0 | 486 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 | 0.3615 |
| tfidf_lr_snippet | test | 990 | 504 | 0 | 0 | 486 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 | 0.3628 |
| tfidf_lr_snippet | unseen | 1200 | 600 | 237 | 120 | 243 | 0.7168 | 0.8333 | 0.4938 | 0.7707 | 0.851 | 0.3502 |
| codebert | val | 990 | 504 | 0 | 0 | 486 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 | 2.945 |
| codebert | test | 990 | 504 | 0 | 0 | 486 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 | 2.82 |
| codebert | unseen | 1200 | 720 | 205 | 0 | 275 | 0.7784 | 1.0 | 0.4271 | 0.8754 | 0.9466 | 2.679 |
| static_only | val | 990 | 504 | 0 | 0 | 486 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 | – |
| static_only | test | 990 | 504 | 0 | 0 | 486 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 | – |
| static_only | unseen | 1200 | 720 | 0 | 0 | 480 | 1.0 | 1.0 | 0.0 | 1.0 | 1.0 | – |

Unseen split per language (F1 / FPR):

| Model | python | java | javascript |
|---|---|---|---|
| tfidf_lr | 0.6957 / 0.875 | 1.0 / 0.0 | 0.8571 / 0.6667 |
| tfidf_svm | 0.7328 / 0.7292 | 1.0 / 0.0 | 0.8587 / 0.6583 |
| tfidf_rf | 0.5321 / 1.0 | 1.0 / 0.0 | 0.8541 / 0.6833 |
| tfidf_lr_snippet | 0.402 / 0.9875 | 1.0 / 0.0 | 1.0 / 0.0 |
| codebert | 0.7908 / 0.5292 | 1.0 / 0.0 | 0.8602 / 0.65 |

Training: TF-IDF models 1.1 s (LR), 1.26 s (SVM), 1.83 s (RF), 1.77 s (LR snippet). CodeBERT: `microsoft/codebert-base`, 3 epochs, batch 16, lr 2e-05, max_len 256, cuda (NVIDIA GeForce RTX 3060), 102.9 s; loss per epoch 0.16736, 0.00027, 0.00023.

**Why §2.1 and §2.3 differ for JavaScript unseen.** In §2.3 the TF-IDF LR has 80 FP and CodeBERT 78 FP on JavaScript unseen. In §2.1 both have 0 FP there. The evaluation script in §2.1 scores only the raw-SQL sinks found by the analyzer, and a sample without one scores 0. The held-out safe family `js_safe_knex` (query-builder calls) has no raw-SQL sink, so it scores 0 in §2.1. In §2.3 its whole snippet is classified, and the model flags most of it. Python and Java counts are identical in both files.

*How produced:* §2.1–2.2 `experiments/eval_detection.py` (part A); §2.3 `experiments/train_classical.py` and `experiments/train_codebert.py` (on `units.jsonl` from `experiments/build_units.py`).

## 3. RQ2: OWASP Benchmark v1.2 SQLi (504 cases; `detection.json` → `B`, `results/tables/detection_B.csv`)

File level: one test case = one file = one label. The `_adapted (5-fold CV)` rows are the domain-adaptation experiment. Five stratified folds (seed 623) are used. For each fold, the model is retrained on the synthetic training units plus the Benchmark slices of the other four folds and scored on the held-out fold. Static rules and fusion weight are unchanged.

| Tool | n | TP | FP | FN | TN | Precision | TPR | FPR | F1 | AUC | Benchmark score (TPR−FPR) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| static | 504 | 254 | 26 | 18 | 206 | 0.9071 | 0.9338 | 0.1121 | 0.9203 | 0.9109 | 0.8217 |
| ml_lr | 504 | 217 | 173 | 55 | 59 | 0.5564 | 0.7978 | 0.7457 | 0.6556 | 0.506 | 0.0521 |
| ml_codebert | 504 | 81 | 76 | 191 | 156 | 0.5159 | 0.2978 | 0.3276 | 0.3776 | 0.5068 | -0.0298 |
| hybrid_lr | 504 | 252 | 26 | 20 | 206 | 0.9065 | 0.9265 | 0.1121 | 0.9164 | 0.8992 | 0.8144 |
| hybrid_codebert | 504 | 98 | 16 | 174 | 216 | 0.8596 | 0.3603 | 0.069 | 0.5078 | 0.897 | 0.2913 |
| semgrep | 504 | 234 | 143 | 38 | 89 | 0.6207 | 0.8603 | 0.6164 | 0.7211 | 0.622 | 0.2439 |
| grep_review | 504 | 241 | 206 | 31 | 26 | 0.5391 | 0.886 | 0.8879 | 0.6704 | 0.499 | -0.0019 |
| ml_lr_adapted (5-fold CV) | 504 | 224 | 108 | 48 | 124 | 0.6747 | 0.8235 | 0.4655 | 0.7417 | 0.7645 | 0.358 |
| hybrid_lr_adapted (5-fold CV) | 504 | 254 | 20 | 18 | 212 | 0.927 | 0.9338 | 0.0862 | 0.9304 | 0.96 | 0.8476 |
| ml_codebert_adapted (5-fold CV) | 504 | 253 | 114 | 19 | 118 | 0.6894 | 0.9301 | 0.4914 | 0.7919 | 0.7859 | 0.4387 |
| hybrid_codebert_adapted (5-fold CV) | 504 | 252 | 3 | 20 | 229 | 0.9882 | 0.9265 | 0.0129 | 0.9564 | 0.9529 | 0.9136 |

Static errors by sink type (`B_static_by_sink`; correct = TP + TN, wrong = FP + FN), next to the ground-truth mix:

| Sink | correct | wrong | GT true | GT false |
|---|---|---|---|---|
| Connection.prepareStatement | 87 | 10 | 49 | 48 |
| Statement.executeUpdate | 63 | 7 | 42 | 28 |
| JdbcTemplate.queryForObject | 46 | 6 | 24 | 28 |
| Statement.execute | 66 | 5 | 38 | 33 |
| JdbcTemplate.batchUpdate | 34 | 5 | 20 | 19 |
| Connection.prepareCall | 55 | 2 | 31 | 26 |
| JdbcTemplate.query | 14 | 2 | 11 | 5 |
| Statement.addBatch | 22 | 2 | 11 | 13 |
| JdbcTemplate.queryForList | 17 | 2 | 10 | 9 |
| JdbcTemplate.queryForRowSet | 14 | 1 | 11 | 4 |
| JdbcTemplate.execute | 15 | 1 | 8 | 8 |
| JdbcTemplate.queryForMap | 14 | 1 | 11 | 4 |
| Statement.executeQuery | 13 | 0 | 6 | 7 |

*(derived)* Wrong total = 44 = static FP 26 + FN 18.

*How produced:* `experiments/eval_detection.py` (part B, `bench_score()`, domain-adaptation CV; the CodeBERT CV runs unless `SQLGUARD_CV_CODEBERT=0`). Semgrep raw output: `results/baselines/semgrep_benchmark.json`.

## 4. RQ3: Real applications (46 sinks; `detection.json` → `C`, `C_rows`, `results/tables/detection_C.csv`)

Sink level. A SQLGuard site matches a ground-truth sink when it is within ±2 lines. A baseline finding matches when it is within [line − 10, line + 2]. Bandit is Python-only (n = 45, DVNA excluded). `C_unmatched_sqlguard_sites` = 0: every SQLGuard site lies on a labelled sink.

| Tool | n | TP | FP | FN | TN | Precision | Recall (TPR) | FPR | F1 | AUC |
|---|---|---|---|---|---|---|---|---|---|---|
| static | 46 | 6 | 2 | 0 | 38 | 0.75 | 1.0 | 0.05 | 0.8571 | 0.9917 |
| ml_lr | 46 | 5 | 3 | 1 | 37 | 0.625 | 0.8333 | 0.075 | 0.7143 | 0.9625 |
| ml_codebert | 46 | 5 | 5 | 1 | 35 | 0.5 | 0.8333 | 0.125 | 0.625 | 0.9083 |
| hybrid_lr | 46 | 6 | 1 | 0 | 39 | 0.8571 | 1.0 | 0.025 | 0.9231 | 0.9958 |
| hybrid_codebert | 46 | 5 | 0 | 1 | 40 | 1.0 | 0.8333 | 0.0 | 0.9091 | 0.9979 |
| semgrep | 46 | 2 | 0 | 4 | 40 | 1.0 | 0.3333 | 0.0 | 0.5 | 0.6667 |
| grep_review | 46 | 5 | 10 | 1 | 30 | 0.3333 | 0.8333 | 0.25 | 0.4762 | 0.7917 |
| bandit | 45 | 5 | 4 | 0 | 36 | 0.5556 | 1.0 | 0.1 | 0.7143 | 0.95 |

Per-sink scores (`C_rows`). Scores ≥ 0.5, i.e. flagged, are in bold. Label 1 = vulnerable.

| Repo | Sink | Label | Matched sites | static | ml_lr | ml_codebert | hybrid_lr | hybrid_codebert |
|---|---|---|---|---|---|---|---|---|
| vulpy | `bad/db.py:15` | 0 | 2 | 0.02 | 0.077 | **0.998** | 0.02 | 0.02 |
| vulpy | `bad/db.py:16` | 0 | 2 | 0.02 | 0.077 | **0.998** | 0.02 | 0.02 |
| vulpy | `bad/db.py:19` | 0 | 1 | **0.5** | 0.207 | 0.0 | 0.354 | 0.25 |
| vulpy | `bad/db_init.py:17` | 0 | 1 | 0.02 | 0.066 | 0.0 | 0.02 | 0.02 |
| vulpy | `bad/db_init.py:20` | 0 | 1 | 0.02 | 0.234 | 0.0 | 0.02 | 0.02 |
| vulpy | `bad/db_init.py:30` | 0 | 1 | 0.02 | 0.205 | 0.0 | 0.02 | 0.02 |
| vulpy | `bad/libmfa.py:12` | 0 | 1 | 0.02 | 0.009 | 0.0 | 0.02 | 0.02 |
| vulpy | `bad/libmfa.py:27` | 0 | 1 | 0.02 | 0.05 | 0.0 | 0.02 | 0.02 |
| vulpy | `bad/libmfa.py:43` | 0 | 1 | 0.02 | 0.05 | 0.0 | 0.02 | 0.02 |
| vulpy | `bad/libmfa.py:59` | 0 | 1 | 0.02 | 0.001 | 0.0 | 0.02 | 0.02 |
| vulpy | `bad/libmfa.py:78` | 0 | 1 | 0.02 | 0.04 | 0.0 | 0.02 | 0.02 |
| vulpy | `bad/libposts.py:14` | 0 | 1 | 0.02 | 0.016 | 0.0 | 0.02 | 0.02 |
| vulpy | `bad/libposts.py:28` | 0 | 1 | 0.02 | 0.002 | 0.0 | 0.02 | 0.02 |
| vulpy | `bad/libuser.py:12` | 1 | 1 | **0.82** | **0.984** | **1.0** | **0.902** | **0.91** |
| vulpy | `bad/libuser.py:25` | 1 | 1 | **0.82** | 0.219 | 0.0 | **0.52** | 0.41 |
| vulpy | `bad/libuser.py:38` | 0 | 1 | 0.02 | 0.079 | 0.001 | 0.02 | 0.02 |
| vulpy | `bad/libuser.py:53` | 1 | 1 | **0.82** | **0.998** | **1.0** | **0.909** | **0.91** |
| vulpy | `good/db_init.py:17` | 0 | 1 | 0.02 | 0.072 | 0.0 | 0.02 | 0.02 |
| vulpy | `good/db_init.py:29` | 0 | 1 | 0.02 | 0.205 | 0.0 | 0.02 | 0.02 |
| vulpy | `good/libmfa.py:12` | 0 | 1 | 0.02 | 0.009 | 0.0 | 0.02 | 0.02 |
| vulpy | `good/libmfa.py:27` | 0 | 1 | 0.02 | 0.05 | 0.0 | 0.02 | 0.02 |
| vulpy | `good/libmfa.py:43` | 0 | 1 | 0.02 | 0.05 | 0.0 | 0.02 | 0.02 |
| vulpy | `good/libmfa.py:59` | 0 | 1 | 0.02 | 0.001 | 0.0 | 0.02 | 0.02 |
| vulpy | `good/libmfa.py:78` | 0 | 1 | 0.02 | 0.04 | 0.0 | 0.02 | 0.02 |
| vulpy | `good/libposts.py:14` | 0 | 1 | 0.02 | 0.016 | 0.0 | 0.02 | 0.02 |
| vulpy | `good/libposts.py:28` | 0 | 1 | 0.02 | 0.002 | 0.0 | 0.02 | 0.02 |
| vulpy | `good/libuser.py:22` | 0 | 1 | 0.02 | 0.001 | 0.0 | 0.02 | 0.02 |
| vulpy | `good/libuser.py:61` | 0 | 1 | **0.82** | 0.251 | 0.0 | **0.536** | 0.41 |
| vulpy | `good/libuser.py:92` | 0 | 1 | 0.02 | 0.042 | 0.0 | 0.02 | 0.02 |
| vulpy | `good/libuser.py:103` | 0 | 1 | 0.02 | 0.079 | 0.001 | 0.02 | 0.02 |
| dvpwa | `sqli/dao/course.py:18` | 0 | 1 | 0.02 | 0.065 | 0.0 | 0.02 | 0.02 |
| dvpwa | `sqli/dao/course.py:37` | 0 | 1 | 0.02 | **0.636** | **1.0** | 0.02 | 0.02 |
| dvpwa | `sqli/dao/course.py:47` | 0 | 1 | 0.02 | 0.237 | 0.0 | 0.02 | 0.02 |
| dvpwa | `sqli/dao/mark.py:25` | 0 | 1 | 0.02 | 0.374 | 0.001 | 0.02 | 0.02 |
| dvpwa | `sqli/dao/mark.py:37` | 0 | 1 | 0.02 | 0.493 | **0.981** | 0.02 | 0.02 |
| dvpwa | `sqli/dao/review.py:24` | 0 | 1 | 0.02 | 0.432 | 0.003 | 0.02 | 0.02 |
| dvpwa | `sqli/dao/review.py:36` | 0 | 1 | 0.02 | **0.583** | 0.015 | 0.02 | 0.02 |
| dvpwa | `sqli/dao/student.py:17` | 0 | 1 | 0.02 | 0.061 | 0.0 | 0.02 | 0.02 |
| dvpwa | `sqli/dao/student.py:36` | 0 | 1 | 0.02 | **0.675** | **1.0** | 0.02 | 0.02 |
| dvpwa | `sqli/dao/student.py:45` | 1 | 1 | **0.82** | **0.697** | **0.997** | **0.758** | **0.909** |
| dvpwa | `sqli/dao/user.py:23` | 0 | 1 | 0.02 | 0.03 | 0.0 | 0.02 | 0.02 |
| dvpwa | `sqli/dao/user.py:33` | 0 | 1 | 0.02 | 0.052 | 0.0 | 0.02 | 0.02 |
| pygoat | `dockerized_labs/sql_injection_lab/app.py:16` | 0 | 1 | 0.02 | 0.101 | 0.0 | 0.02 | 0.02 |
| pygoat | `dockerized_labs/sql_injection_lab/app.py:25` | 0 | 1 | 0.02 | 0.001 | 0.0 | 0.02 | 0.02 |
| pygoat | `dockerized_labs/sql_injection_lab/app.py:57` | 1 | 1 | **0.95** | **0.986** | **1.0** | **0.968** | **0.975** |
| dvna | `core/appHandler.js:11` | 1 | 1 | **0.95** | **0.977** | **1.0** | **0.964** | **0.975** |

Readings (all from the rows above):
- Static flags all 6 vulnerable sinks and 2 safe ones. `vulpy good/libuser.py:61` (0.82) and `vulpy bad/db.py:19` (0.5) format SQL from function parameters that only ever receive hard-coded seed data. The corpus summary lists both as *latent* cases.
- hybrid_lr brings `bad/db.py:19` down to 0.354 and keeps all 6 vulnerabilities (FP 1). hybrid_codebert brings both static FPs below 0.5 but misses `vulpy bad/libuser.py:25`, the %-formatted INSERT (0.41, CodeBERT 0.0).
- ML alone produces FPs on dvpwa's parameterized `%(name)s` queries (e.g. `course.py:37`, `student.py:36`: CodeBERT 1.0). The gate keeps those at the static 0.02 because the construction is parameterized.

*How produced:* `experiments/eval_detection.py` (part C). Raw baseline output: `results/baselines/semgrep_apps.json`, `results/baselines/bandit_apps.json`.

## 5. Hybrid weight sweep on OWASP Benchmark (`detection.json` → `B_weight_sweep`)

w = weight of the static score (w = 0: ML only on non-gated sinks; w = 1: static only). Models are the ones trained on synthetic data only (no adaptation).

| w_static | LR F1 | LR TPR | LR FPR | LR score | CB F1 | CB TPR | CB FPR | CB score |
|---|---|---|---|---|---|---|---|---|
| 0.0 | 0.8112 | 0.7426 | 0.1034 | 0.6392 | 0.4278 | 0.2831 | 0.0474 | 0.2357 |
| 0.1 | 0.8323 | 0.7757 | 0.1034 | 0.6723 | 0.4298 | 0.2868 | 0.056 | 0.2308 |
| 0.2 | 0.8438 | 0.7941 | 0.1034 | 0.6907 | 0.4286 | 0.2868 | 0.0603 | 0.2265 |
| 0.3 | 0.8642 | 0.8309 | 0.1078 | 0.7231 | 0.4317 | 0.2904 | 0.0647 | 0.2257 |
| 0.4 | 0.8918 | 0.8787 | 0.1078 | 0.7709 | 0.4444 | 0.3015 | 0.0647 | 0.2368 |
| 0.5 | 0.9164 | 0.9265 | 0.1121 | 0.8144 | 0.5078 | 0.3603 | 0.069 | 0.2913 |
| 0.6 | 0.9203 | 0.9338 | 0.1121 | 0.8217 | 0.9203 | 0.9338 | 0.1121 | 0.8217 |
| 0.7 | 0.9203 | 0.9338 | 0.1121 | 0.8217 | 0.9203 | 0.9338 | 0.1121 | 0.8217 |
| 0.8 | 0.9203 | 0.9338 | 0.1121 | 0.8217 | 0.9203 | 0.9338 | 0.1121 | 0.8217 |
| 0.9 | 0.9203 | 0.9338 | 0.1121 | 0.8217 | 0.9203 | 0.9338 | 0.1121 | 0.8217 |
| 1.0 | 0.9203 | 0.9338 | 0.1121 | 0.8217 | 0.9203 | 0.9338 | 0.1121 | 0.8217 |

At w = 0.5 (the default) the sweep equals the `hybrid_lr` / `hybrid_codebert` rows of §3. From w = 0.6 upwards both hybrids give exactly the static result (score 0.8217). With the un-adapted models, no weight beats static alone on the Benchmark.

*How produced:* `experiments/eval_detection.py` (weight sweep block); figure `paper/figures/weight_sweep.pdf` by `experiments/make_figures.py`.

## 6. RQ4: Automated fixing (`results/autofix.json`, `results/autofix_examples.md`, `results/tables/autofix.csv`)

### 6.1 Exploit-based validation (12 executable Python functions on in-memory SQLite)

Each function is run before and after `fix_source()`. *Benign equivalent* counts benign inputs whose result is identical before/after, among the inputs that did not crash the vulnerable version. *Crashed before, work after* counts benign inputs such as `O'Brien` that broke the vulnerable query and work after the fix. An attack *succeeds* when it returns rows/data the benign query would not (for `orderby`: when the injected expression executes).

| Case | Fixes | Benign equivalent | Crashed before, work after | Attacks | Successful before | Successful after |
|---|---|---|---|---|---|---|
| fstring | 1 | 3/3 | 1 | 3 | 2 | 0 |
| concat | 1 | 3/3 | 1 | 3 | 2 | 0 |
| percent | 1 | 3/3 | 1 | 3 | 2 | 0 |
| format | 1 | 3/3 | 1 | 3 | 2 | 0 |
| numeric | 1 | 3/3 | 0 | 2 | 2 | 0 |
| like | 1 | 3/3 | 0 | 1 | 1 | 0 |
| two_values | 1 | 6/6 | 2 | 4 | 2 | 0 |
| builder | 1 | 3/3 | 1 | 3 | 2 | 0 |
| escaped | 1 | 4/4 | 0 | 3 | 0 | 0 |
| orderby | 1 | 2/2 | 0 | 2 | 1 | 0 |
| update | 1 | 3/3 | 1 | 3 | 1 | 0 |
| format_kw | 1 | 3/3 | 1 | 3 | 2 | 0 |
| **total** *(derived)* | 12 | 39/39 | 9 | 33 | 19 | 0 |

Fixed code per case (copied from `fixed_code`):

- `fstring`: `def f(conn, name): ⏎     return conn.execute('SELECT id FROM users WHERE name = ?', (name,)).fetchall()`
- `concat`: `def f(conn, name): ⏎     q = 'SELECT id FROM users WHERE name = ?' ⏎     return conn.execute(q, (name,)).fetchall()`
- `percent`: `def f(conn, name): ⏎     return conn.execute('SELECT id FROM users WHERE name = ?', (name,)).fetchall()`
- `format`: `def f(conn, name): ⏎     q = 'SELECT id FROM users WHERE name = ? ORDER BY id' ⏎     return conn.execute(q, (name,)).fetchall()`
- `numeric`: `def f(conn, uid): ⏎     return conn.execute('SELECT name FROM users WHERE id = ?', (str(uid),)).fetchall()`
- `like`: `def f(conn, term): ⏎     return conn.execute('SELECT id FROM users WHERE name LIKE ?', ('%' + str(term) + '%',)).fetchall()`
- `two_values`: `def f(conn, name, pw): ⏎     q = 'SELECT id FROM users WHERE name = ? AND pw = ?' ⏎     return conn.execute(q, (name, pw)).fetchall()`
- `builder`: `def f(conn, name): ⏎     q = 'SELECT id FROM users WHERE 1=1 AND name = ?' ⏎     return conn.execute(q, (name,)).fetchall()`
- `escaped`: `def f(conn, name): ⏎     return conn.execute('SELECT id FROM users WHERE name = ? AND 1', (name,)).fetchall()`
- `orderby`: `def f(conn, col): ⏎     if not str(col).isidentifier(): ⏎         raise ValueError("invalid SQL identifier") ⏎     return conn.execute(f"SELECT name FROM users ORDER BY {col}").fetchall()`
- `update`: `def f(conn, name): ⏎     conn.execute("UPDATE users SET pw = 'reset' WHERE name = ?", (name,)) ⏎     return conn.execute("SELECT COUNT(*) FROM users WHERE pw = 'reset'").fetchall()`
- `format_kw`: `def f(conn, name): ⏎     return conn.execute('SELECT id FROM users WHERE name = ?', (name,)).fetchall()`

Notes: for `escaped` (manual `replace("'", "''")` + `%`), none of the 3 attacks succeeded even before the fix on SQLite. The fix still parameterizes the query and removes the manual escaping (4/4 benign equal). `orderby` cannot be parameterized, so the fix adds an identifier allow-list check (`str(col).isidentifier()`).

### 6.2 Static validation (fix → re-parse → re-scan with SQLGuard)

Inputs: every vulnerable synthetic test/unseen sample, every OWASP `true` case and every real-app file with a vulnerable sink. `fix_file()` applies up to 8 fixes per file, one at a time, and keeps a fix only if the file still parses. *Clean after* means SQLGuard's own re-scan finds no remaining dynamic sink with static score ≥ 0.5.

| Group | Files (n) | Flagged sinks before | Fixes applied | Flagged sinks after | Files with fix | Files clean after | Files parse after | parameterize | prepared_statement | allowlist |
|---|---|---|---|---|---|---|---|---|---|---|
| synthetic-python | 474 | 492 | 420 | 54 | 420 | 420 | 474 | 402 | – | 18 |
| synthetic-javascript | 366 | 366 | 366 | 0 | 366 | 366 | 366 | 348 | – | 18 |
| synthetic-java | 384 | 384 | 246 | 138 | 246 | 246 | 384 | – | 228 | 18 |
| owasp-benchmark | 272 | 254 | 243 | 11 | 243 | 261 | 272 | – | 212 | 31 |
| real-vulpy | 1 | 3 | 3 | 0 | 1 | 1 | 1 | 3 | – | – |
| real-dvpwa | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | – | – |
| real-pygoat | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | – | – |
| real-dvna | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | – | – |

Arithmetic notes:
- synthetic-python: 492 − 420 = 72 *(derived)*, but 54 sinks remain flagged. The 18 `py_sqlalchemy_text` test samples each have two flagged sites (the `text(...)` wrapper and the `session.execute(...)` call on the same SQL), and one fix clears both (18 × 2 + 456 × 1 = 492 sinks before). Checked while writing this summary with `analyze_source()`; that check is not part of the result files.
- owasp-benchmark: the 272 true cases include 18 that the static front-end does not flag (272 − 254 *(derived)*, = FN 18 in §3). They have no flagged sink to fix and count as clean, so `files_fully_clean_after` (261) = 272 − 11. That is 243 fixed + 18 never flagged.
- 'Clean' is measured by SQLGuard's own analyzer, not by an independent tool or an exploit. The OWASP and real-app fixes were not executed.

### 6.3 Synthetic results by pattern, and the gaps

29 of 34 vulnerable patterns are fixed in every sample *(derived)*. Fully fixed: `java_concat` (18), `java_concat_inline` (18), `java_format` (18), `java_hql` (120), `java_jdbctemplate` (18), `java_orderby` (18), `java_prepared_concat` (18), `java_update` (18), `js_builder` (120), `js_concat` (18), `js_knex_raw` (120), `js_numeric` (18), `js_orderby` (18), `js_sequelize` (18), `js_sqlite` (18), `js_template` (18), `js_template_var` (18), `py_concat` (18), `py_concat_numeric` (18), `py_django_raw` (18), `py_escaped` (18), `py_format` (18), `py_fstring` (18), `py_fstring_var` (18), `py_orderby` (18), `py_pandas` (120), `py_percent` (18), `py_second_order` (120), `py_sqlalchemy_text` (18).

Patterns that are **never** auto-fixed (0 clean):

| Pattern | n | Clean after fix | Shape | Why not fixed |
|---|---|---|---|---|
| java_batch | 120 | 0 | `st.addBatch("INSERT ... '" + v + "')"); st.executeBatch();` | The Java fixer explicitly returns no fix for `Statement.addBatch` (`if member == "addBatch": return None` in `fixers/java_fixer.py`). Turning a Statement batch into a PreparedStatement batch changes the batch structure (one prepared statement with `addBatch()` per row), which the line-local rewrite does not do. The same gap explains the 11 OWASP `true` files left flagged: re-running `fix_file()` while writing this summary showed all 11 are `Statement.addBatch` cases. |
| java_builder | 18 | 0 | `StringBuilder sb = ...; sb.append(...).append(v)...; st.executeQuery(sb.toString());` | The SQL argument is `sb.toString()`. The analyzer's flattened SQL is a single expression with no string-literal part, so the fixer has no SQL template to parameterize. Rewriting StringBuilder chains is not implemented. |
| py_join | 18 | 0 | `parts = ["SELECT ... =", "'" + v + "'"]; c.execute(" ".join(parts))` | The SQL is a `str.join` over a list. It flattens to one opaque expression (`' '.join(parts)`) with no literal part, so the Python fixer returns no fix. |
| py_builder | 18 | 0 | `q = "... WHERE 1=1"; if v: q += " AND col LIKE '%" + v + "%'"; cur.execute(q)` | The SQL variable gets a definition inside an `if` branch. The Python fixer rewrites a variable only when all its definitions are at the same indentation level (`# some definitions are inside branches: leave to a human`), so conditional query building is left to a human. |
| py_helper | 18 | 0 | `def build_query(v): return "... '" + v + "'"` … `cursor.execute(build_query(v))` | The SQL is built in another function (inter-procedural). The sink argument flattens to the call `build_query(name)` with no literal part. Detection works (static 0.95), but the fixer does not rewrite across functions. |

*(derived)* Synthetic total: 1032 of 1224 vulnerable samples clean after fixing. Every unfixed sample belongs to one of these five patterns (120 + 18 + 18 + 18 + 18 = 192). The 'why' column comes from reading `src/sqlguard/fixers/*.py` and probing one sample per pattern (`fix = None` in each case). It is an explanation, not a number from the result files.

### 6.4 Example patches

`results/autofix_examples.md` holds 10 unified diffs. Six are OWASP Benchmark cases (`Connection.prepareCall` → identifier guard on the procedure name; `Statement.executeUpdate` ×2 → new `PreparedStatement` + `setObject`; `Connection.prepareStatement` → second `?` + `setObject(2, param)`; `JdbcTemplate.queryForObject` / `queryForRowSet` → bind arguments). The other four are the real-app fixes: vulpy `bad/libuser.py` (3 sinks → `?` placeholders), dvpwa `sqli/dao/student.py` (`%s` + params tuple), pygoat `app.py` (f-string → `?` + tuple), DVNA `core/appHandler.js` (`?` + Sequelize `replacements`). *Corrected 2026-11-26:* an earlier version of the fixer bound the *procedure name* as a parameter (`{call ?}`), which is syntactically valid but unlikely to be semantically valid on a real JDBC driver. The current fixer adds the identifier guard instead.

*How produced:* `experiments/eval_autofix.py` (`exploit_validation()`, `static_validation()`).

## 7. RQ5: Runtime query guard (`results/runtime_guard.json`, `results/tables/runtime_guard.csv`)

Trained on the train split (2095 queries), evaluated on the test split (2364). Allow-list size (distinct benign train skeletons) = 36. The ML model is a char 1–4-gram TF-IDF + logistic regression on the *masked view* (literals masked). The raw-text ablation uses the same model on the lower-cased raw query.

### 7.1 Every configuration (test split, n = 2,364)

| Configuration | TP | FP | FN | TN | Accuracy | Precision | Recall | F1 | AUC | FPR | FNR | mean inspect µs | p95 inspect µs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| heuristics_only | 1142 | 0 | 7 | 1215 | 0.997 | 1.0 | 0.9939 | 0.9969 | 0.997 | 0.0 | 0.0061 | 26.82 | 41.1 |
| ml_only (raw-text view, ablation) | 1123 | 320 | 26 | 895 | 0.8536 | 0.7782 | 0.9774 | 0.8665 | 0.8263 | 0.2634 | 0.0226 | 530.73 | 803.34 |
| ml_only | 1145 | 40 | 4 | 1175 | 0.9814 | 0.9662 | 0.9965 | 0.9811 | 0.999 | 0.0329 | 0.0035 | 476.62 | 560.67 |
| heuristics+ml | 1149 | 40 | 0 | 1175 | 0.9831 | 0.9664 | 1.0 | 0.9829 | 1.0 | 0.0329 | 0.0 | 418.35 | 699.95 |
| allowlist_only | 1149 | 403 | 0 | 812 | 0.8295 | 0.7403 | 1.0 | 0.8508 | 0.8342 | 0.3317 | 0.0 | 7.53 | 11.2 |
| full_guard (allowlist+heuristics+ml) | 1149 | 40 | 0 | 1175 | 0.9831 | 0.9664 | 1.0 | 0.9829 | 1.0 | 0.0329 | 0.0 | 253.4 | 586.69 |

### 7.2 Per family (block rate for benign families = FP share; detection rate for attack families)

| Family | n | metric | heur. | ML raw (abl.) | ML | heur.+ML | allow-list | full guard |
|---|---|---|---|---|---|---|---|---|
| benign | 501 | block rate | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| benign_escaped_payload | 311 | block rate | 0.0 | 1.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| benign_new_shape | 403 | block rate | 0.0 | 0.0223 | 0.0993 | 0.0993 | 1.0 | 0.0993 |
| boolean_blind | 95 | detection rate | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| comment | 89 | detection rate | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| error_based | 294 | detection rate | 1.0 | 0.9966 | 0.9864 | 1.0 | 1.0 | 1.0 |
| obfuscated | 298 | detection rate | 1.0 | 0.9161 | 1.0 | 1.0 | 1.0 | 1.0 |
| stacked | 110 | detection rate | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| tautology | 88 | detection rate | 0.9205 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| time_blind | 89 | detection rate | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| union | 86 | detection rate | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |

Readings: the heuristics miss 7 of 88 tautologies (0.9205). The raw-text ML ablation blocks **all** 311 escaped-payload benign queries (block rate 1.0), while the masked-view ML blocks none. This is the reason for the masked view. All 40 FPs of `ml_only`, `heuristics+ml` and the full guard come from `benign_new_shape` (0.0993 × 403 ≈ 40 *(derived)*). The allow-list alone blocks every new-shape query (403 FP).

### 7.3 Latency overhead (3,000-query workload; 5 interleaved raw/guarded runs; median reported)

| Backend | Queries | Raw µs/query | Guarded µs/query | Overhead µs | Overhead % | Guard inspect µs (mean) | Raw runs (µs/query) | Guarded runs (µs/query) |
|---|---|---|---|---|---|---|---|---|
| sqlite3 (file) | 3000 | 378.86 | 401.76 | 22.9 | 6.04 | 4.76 | 372.8, 403.2, 373.8, 426.7, 378.9 | 393.9, 401.8, 396.8, 404.3, 409.7 |
| PostgreSQL 16 (Docker, localhost) | 3000 | 826.68 | 872.87 | 46.19 | 5.59 | 4.79 | 837.0, 820.7, 826.7, 835.5, 803.9 | 878.0, 872.9, 857.0, 840.5, 877.5 |

Notes *(derived from the run lists)*: on SQLite the raw runs span 372.8–426.7 µs (range 53.9 µs), which is larger than the 22.9 µs median overhead. On PostgreSQL the raw runs span 803.9–837.0 (33.1 µs) and the guarded runs 840.5–878.0 (37.5 µs). The guard's own inspect cost on this workload is about 4.8 µs (learned shapes; allow-list fast path). The rest of the measured difference is wrapper overhead plus run-to-run noise. The `mean_inspect_us` values in §7.1 (e.g. 253.4 µs for the full guard) are measured on the *test corpus*, where many statements have unknown shapes and go through heuristics + classifier. They are not comparable to the 4.8 µs fast-path figure.

### 7.4 End-to-end on PostgreSQL 16

Attack `SELECT id, username, email FROM users WHERE username = 'x' OR '1'='1'` through `GuardedConnection` (enforce mode): `blocked: SQLGuard blocked a query (tautology, boolean_probe, unknown_query_shape; score=0.90)`. The same query on an unprotected connection returned **1000** rows (the whole users table).

*How produced:* `experiments/eval_runtime_guard.py --pg-dsn ...` (configs, latency(), end-to-end block); PostgreSQL in Docker on 127.0.0.1:55432 (DSN in `experiments/config/local_pg.env`). Figure `paper/figures/guard_families.pdf` by `experiments/make_figures.py`.

## 8. Timing and throughput

| Run | Workload | static s | LR s | CodeBERT s | Semgrep s | Bandit s |
|---|---|---|---|---|---|---|
| A synthetic | 2190 samples, 2208 sinks | 3.78 | 0.76 | 6.37 | 59.33 | 1.78 |
| B OWASP Benchmark | 504 files, 45,280 LOC | 3.29 | 0.27 | 3.11 | 57.58 (all 2,740 test cases) | – |
| C real apps | 4 repos | – | – | – | 28.9 | 1.27 |

*(derived)* Static throughput on the Benchmark: 45,280 LOC / 3.29 s ≈ 13,763 LOC/s. On A: 2190 samples / 3.78 s ≈ 579 samples/s. Semgrep and Bandit times are wall-clock times of the whole CLI subprocess (`run_timed()`), so start-up and registry-rule loading are included. For B, Semgrep scanned all 2,740 Benchmark test cases, not just the 504 SQLi files. The numbers are therefore not a like-for-like comparison with SQLGuard's in-process timings.

Per-sample ML inference on units (§2.3, test split): tfidf_lr 0.2342 ms, tfidf_svm 0.2365 ms, tfidf_rf 0.3349 ms, tfidf_lr_snippet 0.3628 ms, codebert 2.82 ms. The CodeBERT figure is GPU time.

*How produced:* `experiments/eval_detection.py` (`A_timing`, `B_timing`, `C_timing`); `experiments/train_classical.py` / `train_codebert.py` (`ms_per_sample`, `train_seconds`).

## 9. Caveats (threats to validity)

1. **Same author for data and rules.** The synthetic templates (`gen_synthetic_dataset.py`) and the static analyzer rules were written by the same author. Static = 1.0 on both synthetic splits (including unseen) mainly shows that the rules cover the templates, and it is optimistic. The OWASP Benchmark and the real apps are the independent tests.
2. **Dev/test overlap on OWASP Benchmark.** Two generic Java analyzer bugs were found and fixed while crash-testing on the Benchmark (`docs/DEVELOPMENT_LOG.md`, 2026-11-26). (a) Fully-qualified types such as `java.util.HashMap` were read as `java`, so the collection model never triggered. (b) Helper methods taking `HttpServletRequest` were treated as servlet entry points, which killed parameter taint. Static TPR went from 0.33 to 0.93. No Benchmark-specific rules were added, but the Benchmark was used during development, so the §3 static numbers are not a fully blind test.
3. **Runtime heuristics tuned on the query corpus.** The lexical heuristics were refined on the same generated query set (`docs/DEVELOPMENT_LOG.md`), so `heuristics_only` (F1 0.9969, FPR 0.0) is optimistic. The `ml_only` row (masked view, two attack families held out from training) is the cleaner generalization estimate. The query corpus is template-generated (36 + 12 templates); real application traffic is more varied.
4. **Small real-app corpus.** 46 sinks, only **6 vulnerable**, in four teaching apps with deliberately obvious flaws. One sink more or less changes recall by 0.1667. Read the per-row table (§4), not the aggregate precision/recall. No second-order or identifier injection occurs in these apps.
5. **Latency variance.** Run-to-run variation (up to 53.9 µs on SQLite raw runs) is of the same order as the measured overhead (22.9 µs SQLite, 46.19 µs PostgreSQL). The overhead percentages are upper bounds with low precision, measured on one machine over localhost.
6. **Auto-fix validation is mostly static.** Only the 12 Python cases were executed against a database. The rest is 'parses and SQLGuard's own re-scan is clean', which cannot detect a semantically wrong fix (see the `prepareCall` note in §6.4). Files that were never flagged count as 'clean'.
7. **Single run, single seed.** All numbers come from one run (seeds 623 / 2026); no confidence intervals. The 5-fold CV rows are pooled out-of-fold predictions, not a mean ± sd.
8. **Label policy.** `py_escaped` (manual quote doubling) is labelled vulnerable by policy. On SQLite the exploit test found it not exploitable with the 3 payloads used (§6.1, `escaped`: 0 successful before).

## 10. Consistency checks done for this summary

Checked by script (all passed unless listed below): TP+FP+FN+TN = n for every row. Precision, recall, F1, FPR and Benchmark score recompute to the stored 4-decimal values. All B rows have 272 positives / 232 negatives. `detection_{A,B,C}.csv` equal the JSON. `C_rows` reproduce the C TP/FP counts at 0.5. `B_static_by_sink` sums to 504 with 44 wrong = FP 26 + FN 18. Sweep w = 0.5 equals the hybrid rows. Runtime per-family rates reproduce FP/FN. Latency medians equal the medians of the run lists. Auto-fix `kind_*` counts sum to `fixes_applied`.

Differences found (none is an arithmetic error in a result file):
- **ML on JavaScript unseen**: unit-level FP 80 (LR) / 78 (CodeBERT) vs. 0 in the detection evaluation script. Explained in §2.3.
- **synthetic-python auto-fix**: sinks before − fixes ≠ sinks after (72 vs. 54). Explained in §6.2.
- **Interim numbers from development** (recorded before the final runs): 4,496 queries (the file has 4,807). Classical F1 0.98 / 0.82–0.84 (final 1.0 / 0.8324–0.8501, RF 0.7712). CodeBERT 0.982 / 0.845, 94 s (final 1.0 / 0.8754, 102.9 s). 'heuristics+ML F1 0.997, FPR 0.66 %' (final heuristics+ml F1 0.9829, FPR 0.0329; 0.9969 is `heuristics_only`). 'full guard FPR 2.1 %' (final 0.0329). 'guard ≈5 µs/query (<3 %)' (inspect 4.76/4.79 µs, but measured overhead 6.04 % / 5.59 %). The result files are authoritative, and `docs/DEVELOPMENT_LOG.md` now lists only the final values.
- **Runtime attack count in the paper draft (resolved 2026-11-26).** The draft `paper/sections/05_results.tex` said the runtime test split has **1,128** attacks and that the full guard detects all 1,128. `runtime_guard.json` gives TP + FN = 1,149 attack queries (FP + TN = 1,215 benign) in the 2,364 test statements, and the per-family counts sum to 1,149 *(derived)*. The paper was corrected to 1,149. The draft's claim that all 40 FPs come from a *single* template cannot be checked from the result files (only per-family rates are stored); it was verified separately, and all 40 FPs come from template N9. In the same pass the `prepareCall` fix was corrected (Benchmark = 212 rewrites + 31 guards, see §6.4).

## 11. Reproducibility check (2026-11-26)

This is a light check that the shipped code still runs. It was not a re-run of the experiments. Environment: Windows 11, `.venv` with Python 3.10.11, Semgrep 1.187.0, Bandit 1.9.4.

| Command (from the project root, PowerShell) | Outcome |
|---|---|
| `.venv\Scripts\python -m unittest discover -s tests` | **OK**: `Ran 21 tests in 2.340s`, exit code 0 |
| `$env:PYTHONPATH="src"; .venv\Scripts\python -m sqlguard scan tests\samples` | **5 findings** in 1 file (`tests/samples/py_mixed.py`), 9 SQL sinks analysed in 0.02 s, `ml=tfidf`; exit code 1, which the CLI defines as "findings present" (0 = none, 2 = error) |

Findings reported by the scan:

| Line | Rule | hybrid / static / ml | Suggested fix |
|---|---|---|---|
| 7 | SQLI-PY-FSTRING | 0.89 / 0.82 / 0.96 | parameterized, 1 bound parameter (qmark) |
| 15 | SQLI-PY-CONCAT | 0.97 / 0.95 / 0.99 | parameterized, 2 bound parameters |
| 25 | SQLI-PY-IDENTIFIER | 0.94 / 0.95 / 0.93 | identifier allow-list check (`isidentifier()`) |
| 29 | SQLI-PY-PERCENT (manual escaping detected) | 0.95 / 0.90 / 0.99 | parameterized, 1 bound parameter |
| 40 | SQLI-PY-CONCAT | 0.89 / 0.95 / 0.83 | none offered |

Full regeneration of every number needs the commands in `README.md` ("Reproducing the paper") and `data/README.md`. It also needs the `external/` clones, a CUDA GPU for CodeBERT (102.9 s on an RTX 3060) and a local PostgreSQL 16 container for the RQ5 latency and end-to-end rows. That full run was not repeated for this summary.

