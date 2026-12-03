# SQLGuard: Hybrid AI and Static Analysis Framework for SQL Injection Detection and Automated Prevention

CS623 project (Dr. Hedi Hamdi), Jouf University. Author: Abdullah Alruwaili, Dept. of Cybersecurity, College of Computer Science.

SQLGuard finds SQL injection (CWE-89) in **Python, Java and JavaScript** code, explains why a query is dangerous, **rewrites it into a parameterized query**, and can **block injected queries at runtime** before they reach PostgreSQL, MySQL or SQLite. The paper is in [`paper/CS623_SQLi_Paper.pdf`](paper/CS623_SQLi_Paper.pdf).

```
 source code ─► language front-end (AST + taint) ─► program slice ─► ML scorer (TF-IDF LR / CodeBERT)
                        │ static score                                   │ ML score
                        └──────────────► hybrid fusion h = w·s + (1-w)·m ◄┘
                                              │
                            finding + auto-fix (placeholders / PreparedStatement / allow-list)
                                              │
            IDE (VS Code) · pre-commit · CI (SARIF)          runtime guard (DB-API wrapper)
```

![SQLGuard in VS Code: findings and Quick Fix](docs/images/vscode_3_quick_fix.png)

## Main results

| Experiment | SQLGuard | Comparison |
|---|---|---|
| OWASP Benchmark v1.2, 504 SQLi cases (score = TPR − FPR) | 0.822 static, 0.914 hybrid with domain-adapted CodeBERT | CodeQL 0.625 (taint query only) and 0.1078 (all SQLi rules), Semgrep OSS 0.244 |
| 4 vulnerable apps, 46 SQL sinks (F1) | 0.923 (all 6 vulnerabilities, 1 false positive) | CodeQL 0.909, Bandit 0.714, Semgrep 0.500 |
| Automatic fixes, executed attacks | 19 succeeded before the fix, 0 after | |
| Runtime guard, 2,364 test statements | recall 1.000, FPR 0.033, about 5 µs per known query | |

Full tables: [`docs/RESULTS_SUMMARY.md`](docs/RESULTS_SUMMARY.md).

## Repository layout

| Path | Content |
|---|---|
| `src/sqlguard/analyzers/` | Python (`ast`), Java (`javalang`) and JavaScript (`esprima`) taint analyzers |
| `src/sqlguard/fixers/` | automatic rewriting to parameterized queries |
| `src/sqlguard/sqlfrag.py` | turns a dynamically built query into a placeholder template plus parameters |
| `src/sqlguard/ml.py`, `engine.py` | ML scorer and hybrid engine |
| `src/sqlguard/runtime/guard.py` | runtime protection layer (`GuardedConnection`) |
| `src/sqlguard/cli.py`, `sarif.py` | command line, JSON and SARIF 2.1.0 output |
| `integrations/` | VS Code extension, pre-commit hook, GitHub/GitLab CI templates |
| `examples/vscode-demo/` | small workspace for trying the VS Code extension |
| `experiments/` | dataset generators, training and evaluation scripts |
| `data/` | synthetic code corpus, query corpus, ground truth for the real projects |
| `results/` | every measured number (JSON/CSV) |
| `external/` | the five vulnerable test projects (git submodules, pinned commits) |
| `paper/` | the IEEE paper (LaTeX, PDF, Word) and the presentation |
| `docs/` | technical documentation, results summary, reproduction guide, development log, design decisions, literature notes |
| `tests/` | unit tests |

## Quick start (Windows, PowerShell)

```powershell
git clone --recurse-submodules https://github.com/i9x0/sqlguard-cs623.git
cd sqlguard-cs623
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
$env:PYTHONPATH = "src"
.venv\Scripts\python -m sqlguard scan tests\samples
.venv\Scripts\python -m unittest discover -s tests
```

Other commands:

```powershell
.venv\Scripts\python -m sqlguard scan path\to\project --format sarif --base path\to\project > sqlguard.sarif
.venv\Scripts\python -m sqlguard scan app.py --ml codebert        # needs the CodeBERT checkpoint in models/codebert-sqli
.venv\Scripts\python -m sqlguard fix app.py --write               # apply the automatic fixes in place
.venv\Scripts\python -m sqlguard guard-check "SELECT * FROM u WHERE n = 'x' OR '1'='1'"
```

Exit codes: `0` no findings, `1` findings, `2` error. Only the report goes to stdout.

Runtime protection in an application:

```python
import psycopg2
from sqlguard.runtime.guard import GuardedConnection, QueryGuard

conn = GuardedConnection(psycopg2.connect(DSN), QueryGuard.load(), mode="learn")   # record legitimate query shapes
...                                                                                # run the test suite or staging traffic
conn.set_mode("enforce")                                                           # then block anything unusual
```

## Reproducing the paper

Step-by-step instructions, with the expected numbers, are in [`docs/REPRODUCING.md`](docs/REPRODUCING.md). The short version:

```powershell
.venv\Scripts\python experiments\train_classical.py
.venv\Scripts\python experiments\train_codebert.py            # about 100 s on an RTX 3060
.venv\Scripts\python experiments\eval_detection.py
.venv\Scripts\python experiments\eval_codeql.py
.venv\Scripts\python experiments\eval_autofix.py
.venv\Scripts\python experiments\eval_runtime_guard.py --pg-dsn "host=127.0.0.1 port=55432 dbname=postgres user=postgres password=..."
.venv\Scripts\python experiments\make_figures.py
```

The fine-tuned CodeBERT checkpoint (about 500 MB) is not in the repository; `train_codebert.py` recreates it.

The design is described in [`docs/TECHNICAL_DOCUMENTATION.md`](docs/TECHNICAL_DOCUMENTATION.md). The output of the last full test run (22 core tests, 23 + 8 extension tests) is in [`docs/TEST_RESULTS.md`](docs/TEST_RESULTS.md).

## Ethics

The projects in `external/` are intentionally vulnerable teaching applications. They were only read as text and never executed. Attack queries were run only against a local, throw-away database.

## License

MIT for this project (see `LICENSE`). The submodules under `external/` keep their own licenses.
