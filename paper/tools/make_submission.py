"""Assemble the CS623 submission package (folder + zip) from the project tree.

Run from the project root:  python paper/tools/make_submission.py
Excludes: virtual env, third-party cloned repos (external/), the 485 MB CodeBERT
checkpoint (re-trainable), regenerable sample files, caches, and the local
PostgreSQL password file.
"""
import fnmatch
import os
import shutil
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NAME = "CS623_SQLi_Submission_Abdullah_Alruwaili"
OUT = os.path.join(ROOT, "submission", NAME)

SKIP = ["__pycache__", "*.pyc", "*.aux", "*.log", "*.out", "*.blg", "*.synctex.gz", "_build", "local_pg.env",
        "_tmp_*", "build.log", "bib.log"]

PLAN = {
    "01_Research_Paper": [
        ("paper/CS623_SQLi_Paper.pdf", "CS623_SQLi_Paper.pdf"),
        ("paper/CS623_SQLi_Paper.docx", "CS623_SQLi_Paper.docx"),
        ("paper/main.tex", "LaTeX_source/main.tex"),
        ("paper/references.bib", "LaTeX_source/references.bib"),
        ("paper/main.bbl", "LaTeX_source/main.bbl"),
        ("paper/sections", "LaTeX_source/sections"),
        ("paper/figures", "LaTeX_source/figures"),
    ],
    "02_Source_Code": [
        ("src", "src"),
        ("integrations", "integrations"),
        ("tests", "tests"),
        ("experiments", "experiments"),
        ("paper/tools", "paper_tools"),
        ("requirements.txt", "requirements.txt"),
        ("README.md", "README.md"),
        (".gitignore", ".gitignore"),
    ],
    "03_Evaluation_Datasets": [
        ("data/README.md", "README.md"),
        ("data/synthetic/synthetic_dataset.jsonl", "synthetic/synthetic_dataset.jsonl"),
        ("data/synthetic/units.jsonl", "synthetic/units.jsonl"),
        ("data/synthetic/stats.json", "synthetic/stats.json"),
        ("data/queries/queries.jsonl", "runtime_queries/queries.jsonl"),
        ("data/owasp_benchmark_sqli_ground_truth.csv", "real_world/owasp_benchmark_sqli_ground_truth.csv"),
        ("data/realworld_ground_truth.csv", "real_world/realworld_ground_truth.csv"),
        ("data/realworld_corpus_summary.md", "real_world/realworld_corpus_summary.md"),
        ("external/SOURCES.md", "real_world/SOURCES_of_cloned_projects.md"),
    ],
    "04_Result_Summaries": [
        ("docs/RESULTS_SUMMARY.md", "RESULTS_SUMMARY.md"),
        ("results/tables", "tables"),
        ("results/detection.json", "raw/detection.json"),
        ("results/ml_synthetic.json", "raw/ml_synthetic.json"),
        ("results/codebert_synthetic.json", "raw/codebert_synthetic.json"),
        ("results/autofix.json", "raw/autofix.json"),
        ("results/autofix_examples.md", "autofix_examples.md"),
        ("results/runtime_guard.json", "raw/runtime_guard.json"),
        ("results/codeql_eval.json", "raw/codeql_eval.json"),
        ("results/baselines", "raw/baselines"),
    ],
    "05_Technical_Documentation": [
        ("docs/TECHNICAL_DOCUMENTATION.md", "TECHNICAL_DOCUMENTATION.md"),
        ("docs/REPRODUCING.md", "REPRODUCING.md"),
        ("docs/TEST_RESULTS.md", "TEST_RESULTS.md"),
        ("docs/images", "images"),
        ("README.md", "README_project.md"),
        ("integrations/README.md", "INTEGRATIONS.md"),
        ("integrations/vscode-sqlguard/README.md", "VSCODE_EXTENSION.md"),
        ("data/README.md", "DATASETS.md"),
        ("docs/literature_review_notes.md", "literature_review_notes.md"),
        ("docs/verification_log.md", "reference_verification_log.md"),
        ("docs/DEVELOPMENT_LOG.md", "development_log.md"),
        ("docs/DESIGN_DECISIONS.md", "design_decisions.md"),
    ],
    "06_Presentation": [
        ("paper/CS623_SQLi_Presentation.pptx", "CS623_SQLi_Presentation.pptx"),
    ],
}


def skipped(path):
    parts = path.replace("\\", "/").split("/")
    return any(fnmatch.fnmatch(p, pat) for p in parts for pat in SKIP)


def copy(src, dst):
    if os.path.isdir(src):
        for root, dirs, files in os.walk(src):
            dirs[:] = [d for d in dirs if not skipped(d)]
            for f in files:
                s = os.path.join(root, f)
                if skipped(os.path.relpath(s, ROOT)):
                    continue
                d = os.path.join(dst, os.path.relpath(s, src))
                os.makedirs(os.path.dirname(d), exist_ok=True)
                shutil.copy2(s, d)
    else:
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    missing = []
    for folder, items in PLAN.items():
        for src, dst in items:
            s = os.path.join(ROOT, src)
            if not os.path.exists(s):
                missing.append(src)
                continue
            copy(s, os.path.join(OUT, folder, dst))
    shutil.copy2(os.path.join(ROOT, "paper", "tools", "SUBMISSION_INDEX.md"), os.path.join(OUT, "README_FIRST.md"))
    zpath = OUT + ".zip"
    if os.path.exists(zpath):
        os.remove(zpath)
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(OUT):
            for f in files:
                p = os.path.join(root, f)
                z.write(p, os.path.join(NAME, os.path.relpath(p, OUT)))
    n = sum(len(f) for _, _, f in os.walk(OUT))
    size = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(OUT) for f in fs)
    print(f"files: {n}  folder size: {size / 1e6:.1f} MB  zip: {os.path.getsize(zpath) / 1e6:.1f} MB")
    print("missing:", missing or "none")
    print(zpath)


if __name__ == "__main__":
    main()
