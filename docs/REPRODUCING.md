# Reproducing the results

These steps rebuild every number in the paper from scratch. They were run on Windows 11 with Python 3.10, an NVIDIA RTX 3060 (12 GB) and Docker Desktop. Times are approximate.

## 1. Get the code and the evaluation projects

```powershell
git clone --recurse-submodules https://github.com/i9x0/sqlguard-cs623.git
cd sqlguard-cs623
```

The five vulnerable projects used for testing (OWASP BenchmarkJava, vulpy, dvpwa, pygoat, DVNA) come in as submodules under `external/`, pinned to the commits listed in `external/SOURCES.md`. They are intentionally vulnerable. Read them, but don't install or run them.

If you cloned without `--recurse-submodules`, run `git submodule update --init` afterwards.

## 2. Install

```powershell
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\pip install torch --index-url https://download.pytorch.org/whl/cu128   # GPU build, only needed for CodeBERT
```

Check that everything works:

```powershell
.venv\Scripts\python -m unittest discover -s tests
$env:PYTHONPATH = "src"
.venv\Scripts\python -m sqlguard scan tests\samples
```

Expected: `Ran 22 tests ... OK`, then 5 findings in `tests\samples\py_mixed.py`.

## 3. Datasets

The datasets are already in `data/`. To regenerate them (the generators use fixed seeds, so the output is identical):

```powershell
.venv\Scripts\python experiments\gen_synthetic_dataset.py      # 7,800 code samples
.venv\Scripts\python experiments\build_units.py                # sink-level slices
.venv\Scripts\python experiments\gen_query_dataset.py          # 4,807 SQL statements
```

## 4. Train the models

```powershell
.venv\Scripts\python experiments\train_classical.py   # TF-IDF LR / SVM / RF, a few seconds
.venv\Scripts\python experiments\train_codebert.py    # CodeBERT, about 100 s on an RTX 3060
```

The CodeBERT checkpoint is written to `models/codebert-sqli/`. It is not in the repository because the weights file is about 500 MB.

## 5. Run the experiments

| Paper section | Command | Output | Time |
|---|---|---|---|
| RQ1–RQ3 (detection, baselines, domain adaptation) | `.venv\Scripts\python experiments\eval_detection.py` | `results/detection.json`, `results/tables/detection_*.csv` | ~20 min (5 CodeBERT fine-tunes) |
| CodeQL baseline | `.venv\Scripts\python experiments\eval_codeql.py --run` | `results/codeql_eval.json`, `results/tables/codeql.csv`, `results/baselines/codeql_*.sarif`, `codeql_runs.json` | ~14 min with `--run` (OWASP Benchmark alone 454.6 s: 409.6 s database creation, 45.0 s analysis); seconds without it |
| RQ4 (automatic fixes) | `.venv\Scripts\python experiments\eval_autofix.py` | `results/autofix.json`, `results/autofix_examples.md` | ~3 min |
| RQ5 (runtime guard) | see below | `results/runtime_guard.json` | ~5 min |
| Figures | `.venv\Scripts\python experiments\make_figures.py` | `paper/figures/*.pdf` | seconds |

Set `SQLGUARD_CV_CODEBERT=0` before `eval_detection.py` to skip the CodeBERT cross-validation if you have no GPU.

The CodeQL baseline needs the CodeQL bundle (CLI plus its standard query packs; version 2.27.6 was used), installed outside the project. The script finds it through the `CODEQL` environment variable, then `codeql` on the `PATH`, then `~/tools/codeql/codeql`. Databases go to `CODEQL_DB_DIR` (default `~/tools/codeql_dbs`, also outside the project). With `--run`, every database is created again (Java with `--build-mode=none`, so nothing is built) and analysed with the `security-extended` suites. Without `--run`, the saved SARIF files in `results/baselines/` are scored again, and CodeQL only runs for a corpus whose SARIF file is missing. The script calls `codeql version` in both cases, so CodeQL has to be installed either way. On the Benchmark, database creation also infers and fetches the external Java libraries, so the first run needs internet access.

```powershell
$env:CODEQL = "$HOME\tools\codeql\codeql.exe"   # only if codeql is not on the PATH
.venv\Scripts\python experiments\eval_codeql.py --run
```

The runtime experiment needs a throw-away PostgreSQL 16 server:

```powershell
docker run -d --rm --name sqlguard-pg -p 127.0.0.1:55432:5432 -e POSTGRES_PASSWORD=<pick-one> postgres:16-alpine
.venv\Scripts\python experiments\eval_runtime_guard.py --pg-dsn "host=127.0.0.1 port=55432 dbname=postgres user=postgres password=<pick-one>"
docker stop sqlguard-pg
```

Latency numbers vary from run to run by a few percent; the accuracy numbers do not.

## 6. Build the paper

```powershell
cd paper
pdflatex main; bibtex main; pdflatex main; pdflatex main
python tools\build_docx.py --pdf      # Word version (needs python-docx and PyMuPDF)
```

## What to expect

The main numbers you should get back:

| Experiment | Result |
|---|---|
| OWASP Benchmark, static analysis | TPR 0.934, FPR 0.112, score 0.822 |
| OWASP Benchmark, hybrid with adapted CodeBERT (5-fold CV) | TPR 0.926, FPR 0.013, score 0.914 |
| OWASP Benchmark, CodeQL taint query only (`java/sql-injection`) | TPR 1.000, FPR 0.375, score 0.625 |
| OWASP Benchmark, CodeQL all SQLi rules (adds `java/concatenated-sql-query`) | TPR 1.000, FPR 0.892, score 0.1078 |
| Real applications (46 sinks), hybrid LR | F1 0.923 |
| Real applications (46 sinks), CodeQL | F1 0.909 |
| Automatic fixes, executed attacks after fixing | 0 of 19 succeed |
| Runtime guard, full configuration | recall 1.000, FPR 0.033 |

All of them, with the full tables, are in `docs/RESULTS_SUMMARY.md`.
