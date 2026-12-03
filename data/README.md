# Evaluation datasets

This folder holds every dataset used by the SQLGuard experiments. The results computed on these datasets are summarized in `docs/RESULTS_SUMMARY.md`. All counts below were taken from the files themselves on 2026-11-26.

| File | Format | Records | Used by |
|---|---|---|---|
| `synthetic/synthetic_dataset.jsonl` | JSON Lines | 7,800 code samples | RQ1, RQ4 |
| `synthetic/stats.json` | JSON | counts per language/split/label | documentation |
| `synthetic/units.jsonl` | JSON Lines | 7,800 sink-level ML units | ML training (RQ1–RQ3) |
| `synthetic/files/` | source files | 2,190 (`.py` / `.java` / `.js`) | Semgrep / Bandit baselines (RQ1) |
| `owasp_benchmark_sqli_ground_truth.csv` | CSV | 504 test cases | RQ2, RQ4 |
| `realworld_ground_truth.csv` | CSV | 46 SQL sinks | RQ3, RQ4 |
| `realworld_corpus_summary.md` | Markdown | – | labelling notes for both CSVs |
| `queries/queries.jsonl` | JSON Lines | 4,807 SQL statements | RQ5 (runtime guard) |

---

## 1. Synthetic code corpus: `synthetic/synthetic_dataset.jsonl`

Small, realistic functions (Python, Java, JavaScript) that hand SQL to a database API. Each sample is either vulnerable (attacker-controlled data reaches the SQL text, CWE-89) or safe (parameterized, constant, cast, allow-listed, ORM, ...). There is one JSON object per line.

| Field | Type | Meaning |
|---|---|---|
| `id` | string | `syn-00000` … `syn-07799` |
| `language` | string | `python` (3,480), `java` (2,280), `javascript` (2,040) |
| `pattern` | string | template family. 65 in total: Python 29 (15 vulnerable, 14 safe), Java 19 (10 / 9), JavaScript 17 (9 / 8) |
| `label` | int | 1 = vulnerable, 0 = safe. The label is fixed by the pattern |
| `code` | string | the function source (Python samples include their imports) |
| `held_out` | bool | true for the 10 patterns reserved for the unseen-family test |
| `split` | string | `train` 4,620 · `val` 990 · `test` 990 · `unseen` 1,200 |

- **Generation.** `experiments/gen_synthetic_dataset.py --per-pattern 120` (seed 623) produces 120 unique samples per pattern. Identifiers, tables, columns, input sources (HTTP request, cookies, headers, `sys.argv`, environment, ...), drivers and distracting statements are randomized.
- **Split.** The 10 held-out patterns go entirely to `unseen`. Each remaining pattern is split 70/15/15 into train/val/test, in shuffled order.
- **Held-out patterns.** Vulnerable: `py_second_order`, `py_pandas`, `java_hql`, `java_batch`, `js_knex_raw`, `js_builder`. Safe: `py_safe_in_list`, `py_safe_isdigit`, `java_safe_jpa`, `js_safe_knex`. Each has 120 samples.
- **Label policy.** Labels describe the template, not an exploit test. For example, `py_escaped` (manual quote doubling followed by `%` formatting) is labelled vulnerable because hand escaping is not an accepted defence.

## 2. `synthetic/stats.json`

Written by the generator: `total` (7,800), `patterns` (65) and `by_lang_split_label`. The keys of `by_lang_split_label` have the form `"<language>|<split>|<label>"` and the values are counts. Example: `"python|unseen|1": 240`.

## 3. Sink-level ML units: `synthetic/units.jsonl`

There is one unit per synthetic sample, produced by running SQLGuard's static front-end on the sample (`experiments/build_units.py`). The unit is the program slice of the sink with the highest static risk. A sample with no raw-SQL sink (ORM / query-builder code) contributes its whole snippet instead, with `construction = "none"`.

| Field | Meaning |
|---|---|
| `id`, `language`, `pattern`, `split`, `label`, `code` | copied from the sample |
| `text` | the slice given to the ML models: the enclosing signature plus the statements that build the SQL and the sink line |
| `construction` | how the SQL is built: `concat` 2,760 · `parameterized` 1,920 · `fstring` 720 · `template` 600 · `constant` 600 · `builder` 360 · `percent` 360 · `format` 240 · `none` 240 |
| `static_score` | static-analysis risk in [0, 1] (e.g. 0.95 direct source, 0.82 function parameter, 0.02 constant/parameterized) |
| `taint` | 0 none · 1 sanitized (cast/sanitizer) · 2 unknown origin · 3 function parameter · 4 direct user-input source (`src/sqlguard/models.py`) |

`train_classical.py` and `train_codebert.py` train on the `train` units and report results on `val`/`test`/`unseen`. The `code` field is also used for the whole-snippet ablation (`tfidf_lr_snippet`).

## 4. `synthetic/files/`

These are the 990 `test` and 1,200 `unseen` samples written out as real source files, laid out as `files/<split>/<language>/<id>.<ext>`. The counts are test: python 450, java 288, javascript 252; unseen: python 480, java 360, javascript 360. Semgrep and Bandit can only scan files, which is why these exist. `experiments/eval_detection.py` (re)writes them on every run. They are git-ignored.

## 5. OWASP Benchmark ground truth: `owasp_benchmark_sqli_ground_truth.csv`

These are all 504 `sqli` test cases of OWASP Benchmark Java v1.2: **272 true** (real vulnerability) and **232 false** (trap). Each file has exactly one SQL sink, once commented-out lines are skipped.

| Column | Meaning |
|---|---|
| `repo` | `BenchmarkJava` |
| `file` | path relative to `external/BenchmarkJava/`, e.g. `src/main/java/org/owasp/benchmark/testcode/BenchmarkTest00008.java` |
| `line` | 1-based line holding the sink method name |
| `language` | `java` |
| `sink` | e.g. `Connection.prepareStatement`, `Statement.executeUpdate`, `JdbcTemplate.queryForObject` (13 sink types; per-sink counts in `realworld_corpus_summary.md`) |
| `label` | 1 / 0, copied from the `real vulnerability` column of the official `expectedresults-1.2.csv` |
| `cwe` | 89 on every row (the category under test, whatever the label) |
| `evidence` | template-generated text naming the source API, any propagation construct found and the official expected result. It is not a hand-written trace per case |
| `test_name` | e.g. `BenchmarkTest00008` |

## 6. Real-application ground truth: `realworld_ground_truth.csv`

These are 46 raw-SQL sinks in four intentionally vulnerable teaching apps, labelled by reading the data flow by hand. 6 are vulnerable and 40 safe.

| Repo | Sinks | Vulnerable |
|---|---|---|
| vulpy (`bad/` + `good/`) | 30 | 3 (`bad/libuser.py` lines 12, 25, 53) |
| dvpwa | 12 | 1 (`sqli/dao/student.py:45`) |
| pygoat (Flask SQLi lab) | 3 | 1 (`dockerized_labs/sql_injection_lab/app.py:57`) |
| dvna | 1 | 1 (`core/appHandler.js:11`) |

The columns are the same as in §5, without `test_name`. `file` is relative to `external/<repo>/`. `language` is `python` or `javascript`. `label` = 1 when attacker-controlled data reaches the SQL text through concatenation, formatting or interpolation. `evidence` is a short hand-written justification. Exclusions are documented in `realworld_corpus_summary.md`: ORM / query-builder calls, commented-out sinks, SQL migration files, and code inside templates or READMEs. That file also lists the latent cases and hard negatives.

## 7. Runtime query corpus: `queries/queries.jsonl`

These are the SQL statements an application sends to the database: benign traffic plus injected statements. They are used to train and evaluate the runtime guard.

| Field | Meaning |
|---|---|
| `sql` | the full statement as sent to the driver |
| `label` | 0 benign, 1 attack |
| `family` | `benign`, `benign_new_shape`, `benign_escaped_payload`, or one of 8 attack families: `tautology`, `union`, `boolean_blind`, `time_blind`, `error_based`, `stacked`, `comment`, `obfuscated` |
| `template` | `T0`…`T35` (application templates) or `N0`…`N11` (new-feature templates); 48 ids |
| `split` | `train` / `val` / `test` |

Counts per split and family (counted from the file):

| Family | Label | train | val | test | total |
|---|---|---|---|---|---|
| benign | 0 | 1,041 | 180 | 501 | 1,722 |
| benign_escaped_payload | 0 | 0 | 0 | 311 | 311 |
| benign_new_shape | 0 | 0 | 0 | 403 | 403 |
| boolean_blind | 1 | 180 | 20 | 95 | 295 |
| comment | 1 | 174 | 32 | 89 | 295 |
| error_based | 1 | 0 | 0 | 294 | 294 |
| obfuscated | 1 | 0 | 0 | 298 | 298 |
| stacked | 1 | 159 | 30 | 110 | 299 |
| tautology | 1 | 184 | 26 | 88 | 298 |
| time_blind | 1 | 180 | 28 | 89 | 297 |
| union | 1 | 177 | 32 | 86 | 295 |
| **total** | | **2,095** | **348** | **2,364** | **4,807** |

- **Generation.** `experiments/gen_query_dataset.py` (seed 2026) builds the corpus in four parts:
  - 60 benign fills per application template. Values include tricky but benign data such as `O''Brien`, `Black or White`, `tea; coffee`, `1=1 tutorial` and `50% off`.
  - 40 fills per new-feature template.
  - 300 attacks per family: a payload placed unescaped into one value slot of a random template, which is exactly what a string-concatenating application sends.
  - 40 escaped-payload benign queries per family: the payload as correctly escaped *data* inside a literal.

  Exact duplicates are then removed and the remaining rows shuffled.
- **Split.** `benign_new_shape`, `benign_escaped_payload` and the held-out attack families `error_based` and `obfuscated` go only to `test`. All other rows are split 60/10/30 (train/val/test) by position after shuffling.
- Test split: 1,215 benign + 1,149 attacks.

---

## Sources and licences

The synthetic corpus and the query corpus are generated by this project's scripts and contain no third-party code.

The two ground-truth CSVs refer to code in `external/`. That code is **not** part of this folder: the CSVs store paths, line numbers, sink names, labels and short evidence text. The `external/` clones are git-ignored. Details from `external/SOURCES.md`:

| Repo | Upstream | Commit | Licence |
|---|---|---|---|
| BenchmarkJava (v1.2) | https://github.com/OWASP-Benchmark/BenchmarkJava | `10dfcc54ad02dcfcb358b0ba4a0fef8c919a6d17` | GPL-2.0 |
| vulpy | https://github.com/fportantier/vulpy | `5249cc8b05a1c37f6b2f757b1cf16a509c327122` | MIT, (c) 2019 Fabian Martinez Portantier |
| dvpwa | https://github.com/anxolerd/dvpwa | `4a8f4a43fafcc1b304f1b97d0f0a8dea755a7756` | MIT-style, (c) 2017 Oleksandr Kovalchuk |
| pygoat | https://github.com/adeyosemanputra/pygoat | `2aa4cc14f251e4a780e94e200aed6b36a5b15c21` | MIT, (c) 2020 pygoat |
| dvna | https://github.com/appsecco/dvna | `9ba473add536f66ac9007966acb2a775dd31277a` | MIT, (c) 2023 Appsecco Ltd. |

The OWASP labels come from the Benchmark's own `expectedresults-1.2.csv`. All five repositories are intentionally vulnerable and untrusted. They are kept as read-only text and were never installed, built or executed. Line numbers in the CSVs are tied to the commits above.

## How to regenerate

Run these from the project root (PowerShell), using the project venv:

```powershell
# synthetic corpus + stats.json (deterministic, seed 623)
.venv\Scripts\python experiments\gen_synthetic_dataset.py --per-pattern 120 --out data/synthetic
# sink-level units (needs src/ on the path; the script adds it itself)
.venv\Scripts\python experiments\build_units.py
# runtime query corpus (deterministic, seed 2026)
.venv\Scripts\python experiments\gen_query_dataset.py
# synthetic/files/ is (re)written as the first step of the detection experiment
.venv\Scripts\python experiments\eval_detection.py
```

- The external repositories must first be cloned at the commits above (`git clone --depth 1`, then check out the listed commit) into `external/<repo>/`. `eval_detection.py` and `eval_autofix.py` read them.
- The two ground-truth CSVs are **not** regenerated by a script in `experiments/`. They were built once (2026-11-26, see `docs/DEVELOPMENT_LOG.md`): the sinks were located by a scripted scan, OWASP labels were copied from `expectedresults-1.2.csv`, and the real-app labels were assigned by hand. Treat them as fixed inputs.
- `units.jsonl` depends on the static analyzer in `src/sqlguard/`, so a changed analyzer gives different slices and scores.
