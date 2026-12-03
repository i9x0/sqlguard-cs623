# CS623 Project Submission: README FIRST

**Title:** Hybrid AI and Static Analysis Framework for SQL Injection Detection and Automated Prevention
**Author:** Abdullah Alruwaili, Dept. of Cybersecurity, College of Computer Science, Jouf University
**Course / Instructor:** CS623, Dr. Hedi Hamdi
**Repository:** https://github.com/i9x0/sqlguard-cs623 (same content, plus the test projects as git submodules)

## Where each required deliverable is

| Required deliverable (project brief) | Folder | Main file(s) |
|---|---|---|
| Research paper (IEEE, 8–12 pages) | `01_Research_Paper/` | `CS623_SQLi_Paper.pdf` (12 pp.), editable `CS623_SQLi_Paper.docx`, `LaTeX_source/` (Overleaf-ready) |
| Source code of the tool / plugin | `02_Source_Code/` | `src/sqlguard/` (tool), `integrations/` (VS Code extension, pre-commit hook, GitHub/GitLab CI), `tests/` (unit tests), `experiments/` (dataset generators, training, evaluation scripts) |
| Evaluation datasets | `03_Evaluation_Datasets/` | `synthetic/` (7,800 labelled code samples), `runtime_queries/` (4,807 SQL statements), `real_world/` (ground truth for 504 OWASP Benchmark cases and 46 real-application SQL sinks); see `README.md` there |
| Result summaries | `04_Result_Summaries/` | `RESULTS_SUMMARY.md` (all experiments, including the CodeQL, Semgrep and Bandit baselines), `tables/*.csv`, `raw/*.json` (every number in the paper), `autofix_examples.md` |
| Technical documentation | `05_Technical_Documentation/` | `TECHNICAL_DOCUMENTATION.md` (architecture, algorithms, interfaces, limitations), `REPRODUCING.md` (step-by-step reproduction with expected numbers), `TEST_RESULTS.md` (output of the full test run), VS Code extension guide with screenshots, integration and dataset guides, literature notes, development log |
| Presentation | `06_Presentation/` | `CS623_SQLi_Presentation.pptx` (17 slides with speaker notes) |

## Quick start

```powershell
cd 02_Source_Code
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
$env:PYTHONPATH = "src"
.venv\Scripts\python -m sqlguard scan tests\samples
.venv\Scripts\python -m unittest discover -s tests
```

## Not included (size / licence) and how to obtain them

* **Fine-tuned CodeBERT checkpoint (~485 MB):** re-create with `experiments/train_codebert.py` (≈100 s on an RTX 3060). The default TF-IDF models are included in `src/sqlguard/resources/`.
* **Third-party vulnerable projects** (OWASP BenchmarkJava, vulpy, dvpwa, pygoat, DVNA): not redistributed in this package; exact repositories and commit hashes are in `03_Evaluation_Datasets/real_world/SOURCES_of_cloned_projects.md`. Cloning the GitHub repository with `--recurse-submodules` fetches them at those commits.
* **Python virtual environment:** install from `requirements.txt`.
