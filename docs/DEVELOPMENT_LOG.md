# Development log: CS623 SQLi project

Paper title: **Hybrid AI and Static Analysis Framework for SQL Injection Detection and Automated Prevention**
Course: CS623 (Dr. Hedi Hamdi), deadline **2026-12-11**. Brief: `01_Course_Instructions/Project_CS623.pdf`.

## 2026-11-25: Kick-off

Read the instructor brief and set up the project.

- Deliverables from the brief: IEEE paper (8–12 pp: Intro, Lit Review, Methodology, Implementation, Results & Discussion, Conclusion & Future Work, IEEE references), source code, evaluation datasets/result summaries and technical documentation. Grading: research depth 30 %, implementation 15 %, paper 40 %, presentation & evidence 15 %.
- Machine check: Python 3.10, Node, Docker 29.9, MiKTeX (IEEEtran.cls present), RTX 3060 12 GB. Missing at the start: torch, pandas, matplotlib, Java JDK.
- Decisions: download what the experiments need (pip libraries, PyTorch CUDA, CodeBERT, the postgres image, the vulnerable repos); single author; paper as LaTeX IEEE + PDF + Word.
- Created `CS623_SQLi_Project/` with a venv (`.venv`).
- Started three workstreams that ran alongside the core implementation:
  1. literature review and a verified `paper/references.bib`;
  2. cloning the vulnerable repos into `external/` and building the ground-truth CSVs in `data/`;
  3. the VS Code extension, pre-commit hook and CI integration in `integrations/`.
- Installed pandas, matplotlib, scikit-learn, sqlparse, psycopg2-binary, bandit, semgrep, torch (cu128) and transformers.

## 2026-11-26: Core framework, data, models, runtime layer

### Workstreams completed

- Corpus: cloned BenchmarkJava (v1.2), vulpy, dvpwa, pygoat and DVNA into `external/` (commits and licences in `external/SOURCES.md`) and pulled `postgres:16-alpine`. Ground truth: `data/owasp_benchmark_sqli_ground_truth.csv` (504 cases: 272 true / 232 false, labels from the official expectedresults CSV) and `data/realworld_ground_truth.csv` (46 SQL sinks in the 4 apps, 6 vulnerable). Nothing from the repos was executed.
- Integrations: `integrations/vscode-sqlguard` (plain-JS extension, 23 + 8 unit tests pass against a stub CLI), `integrations/pre-commit`, and `integrations/ci` (GitHub Actions + GitLab CI with SARIF, `sqlguard_gate.py`). The extension was not run inside real VS Code (`code` is not on PATH, only Cursor).
- Literature: `paper/references.bib` (55 verified entries), `docs/literature_review_notes.md` and `docs/verification_log.md`. Unverified items are flagged there (e.g. the OWASP Benchmark scoring formula and the 94 % figure from Thomas et al. 2009).

### Built (`src/sqlguard`)

Python AST analyzer and fixer; Java (javalang) analyzer with constant folding, collection models and method summaries, plus a PreparedStatement fixer; JavaScript (esprima) analyzer and fixer; `sqlfrag.parameterize` (aware of quotes, LIKE, identifiers and IN lists); the hybrid engine; the CLI (`scan`/`fix`/`guard-check`, with text/JSON/SARIF output); and the runtime guard (`runtime/guard.py`).

### Data

- `data/synthetic/synthetic_dataset.jsonl`: 7,800 samples from 65 patterns (Python 29, Java 19, JS 17), with 10 families held out as "unseen".
- `data/queries/queries.jsonl`: benign queries plus 8 attack families, 2 of them held out. The final corpus has 4,807 statements (see the 2026-11-26 corrections below).

### Errors and fixes

- Generator bugs. A variable-name collision (`q` reused as both the SQL variable and the input) made 2 % of the py_builder samples actually safe. `await` inside non-async JS callbacks made 297 JS samples unparsable. A numeric slot inside a quoted date made some "attacks" harmless, and one injected payload lost its closing quote. *Lesson: validate generated data with the parsers and analyzers before training.*
- Java analyzer. Fully-qualified types (`java.util.HashMap`) were read as `java`, so the collection model never triggered. Helper methods taking `HttpServletRequest` were treated as servlet entry points, which killed parameter taint. Both were found while crash-testing on the OWASP Benchmark, and fixing them raised TPR from 0.33 to 0.93. *Both are generic Java semantics bugs and no Benchmark-specific rules were added. The paper discloses this as dev/test overlap.*
- The Python fixer re-evaluated value expressions (`request.form.get(...)`) instead of using the variable. It now rewrites only inline string-building definitions.
- Runtime guard. Regexes written by a patch script through a shell heredoc got literal backspace characters instead of `\b`, so the heuristics silently never matched. Repaired. The heuristics now run on the literal-masked query, so benign values like 'tea; coffee' no longer trigger them. *Caveat: the heuristics were refined on the same generated query set, so their numbers are optimistic. The ML-only row is the cleaner generalisation estimate.*
- The first PostgreSQL latency run reported +188 % overhead. This was an artifact of non-interleaved runs plus exceptions from `fetchall()` on UPDATE. Re-measured with interleaved runs, median of 5: the guard's inspect cost is about 4.8 µs/query, and the end-to-end overhead is +5.6 % on PostgreSQL and +6.0 % on SQLite, within run-to-run variance.

### Results

Classical TF-IDF models: F1 1.0 on the test split; unseen-family F1 .832 (LR), .850 (SVM), .771 (RF). CodeBERT: F1 1.0 on test and .875 on unseen, after 102.9 s of training on the RTX 3060. Runtime guard: heuristics+ML F1 .983, FPR .033; full guard recall 100 %, F1 .983, FPR .033. PostgreSQL end-to-end: the guard blocked a tautology attack, while the unprotected connection leaked 1,000 rows.

## 2026-11-26 (cont.): Evaluation, auto-fix, paper

### Evaluation (final numbers in `results/`)

- OWASP Benchmark SQLi (504): static TPR .934 / FPR .112 (score .822); Semgrep OSS .244; keyword review −.002. ML trained only on synthetic data does not transfer (LR .052, CodeBERT −.030). With 5-fold domain adaptation, hybrid CodeBERT reaches .914 (FPR .013) and hybrid LR .848.
- Real apps (46 sinks / 6 vulnerable): hybrid LR F1 .923; static .857; Bandit .714; Semgrep .500; keyword review .476.
- Auto-fix: 12 executable Python cases with 33 attacks; 19 succeeded before the fix and 0 after, and benign behaviour is identical. Static validation: JS 366/366, Python 420/474, Java 246/384, Benchmark 243/254 detected sinks, real apps 6/6.
- Runtime guard (2,364 test statements): full guard recall 1.0, FPR .033, with all FPs coming from one never-seen template. On escaped-payload benign queries, masked-view ML blocks 0 % and raw-text ML blocks 100 %. Overhead is about 4.8 µs/query for known shapes.

### Errors and fixes

- The JS analyzer recursed infinitely on `obj.prop = …` (DVNA). Member assignments are now handled separately.
- Java fixer: the SQL variable was not resolved to its definition; a `(` regex mismatch; multi-line declarations; a Statement obtained from a helper (now uses `stmt.getConnection()`); and `JdbcTemplate.batchUpdate`. After these fixes the Benchmark fix rate went from 0 to 243/254.
- The Python fixer left manual quote-escaping in place, which caused double escaping (the O'Brien case passed 3/4). The escaping line is now removed (4/4).
- Root cause of the recurring "backspace in regex" bug: the shell commands used to write those patches (heredocs and inline Python) collapsed doubled backslashes, so `\b` became a backspace character. *Lesson: write backslash-heavy code with an editor or direct file writes, not shell heredocs.* A unit test now fails on control characters in sources.
- Runtime ML on raw text blocked benign values containing attack words (a unit test caught it). The classifier now sees the literal-masked query. An escaped-payload benign family and a raw-view ablation were added to show the effect.
- The first PDF-to-Word conversion through Word COM produced a broken 24-page layout. It was replaced by a python-docx IEEE build (`paper/tools/build_docx.py`, see the Word entry below).
- The VS Code extension's CLI tests (8) now pass against the real core, after exit code 2 was added for missing paths.

### Paper

`paper/main.tex` (+ `sections/`, `figures/`), compiled to `paper/CS623_SQLi_Paper.pdf`: 11 pages in IEEEtran, including 55 references.

## 2026-11-26: Corrections after the results cross-check

Writing `docs/RESULTS_SUMMARY.md`, `data/README.md`, `results/tables/autofix.csv` and `runtime_guard.csv` included a cross-check of every number against the result files. It found:

- The paper said the runtime test split has 1,128 attacks. The final corpus (after the escaped-payload family was added) has **1,149**. Fixed in the abstract, results and conclusion. Also verified that all 40 runtime FPs come from one never-seen template (N9).
- The Java fixer turned `prepareCall("{call " + bar + "}")` into `{call ?}`. That parses and re-scans clean, but it binds a procedure name, which is invalid on real JDBC. `sqlfrag` now treats a value after CALL/EXEC/EXECUTE as an identifier, so it gets a guard instead. Benchmark fixes: 243/254 = 212 bound-parameter rewrites + 31 identifier guards. *Lesson: parse + re-scan validation does not prove semantic validity.*
- Final numbers (authoritative values are in `results/` and `docs/RESULTS_SUMMARY.md`): 4,807 queries; LR/SVM/RF unseen F1 .832/.850/.771; CodeBERT 1.0/.875 (102.9 s); full guard F1 .983, FPR .033; inspect ≈4.8 µs; end-to-end +6.0 % SQLite / +5.6 % PostgreSQL (within run-to-run variance).
- The auto-fix evaluation was re-run after the CALL fix. Unit tests: 21/21 OK.

## 2026-11-26: Presentation

- Built `paper/CS623_SQLi_Presentation.pptx` (17 slides, 16:9, speaker notes on every slide, native editable charts from `results/*.json`). The generator is `paper/tools/build_slides.js`. The deck uses the corrected numbers (1,149 attacks; 212 + 31 Benchmark fixes) and avoids the invalid `{call ?}` example.
- Rendering the slides through PowerPoint 16 (COM) showed the negative-value labels on slide 12 overlapping the category names. Fixed by moving the category axis labels to the low side (TickLabelPosition = low). Slides 2, 6, 9 and 14 were checked visually: no overflow.

## 2026-11-26: Word version and close-out

- Built `paper/CS623_SQLi_Paper.docx` from the LaTeX sources with `paper/tools/build_docx.py` (run with the system `python`; needs python-docx and PyMuPDF). The result is IEEE two-column with real Word tables and equations, and it renders to 11 pages in Word (`paper/CS623_SQLi_Paper_from_Word.pdf`). Pages 1 and 6 were checked visually. Figure 1 is an image in the Word copy (not editable).
- Reference count: 55 entries in `references.bib`, 54 cited in the paper (BibTeX prints only cited entries).
- Stopped the local `sqlguard-pg` container. It was started with `--rm`, so it is removed; re-create it with the command in README.md to re-run the PostgreSQL experiment.

Deliverables: the paper (`paper/CS623_SQLi_Paper.pdf`, `.docx`, LaTeX in `paper/main.tex`), the presentation (`paper/CS623_SQLi_Presentation.pptx`), source code (`src/`, `integrations/`, `tests/`), datasets and summaries (`data/`, `results/`, `docs/RESULTS_SUMMARY.md`), and technical documentation (`docs/TECHNICAL_DOCUMENTATION.md`, `README.md`). Design decisions are listed in `docs/DESIGN_DECISIONS.md`.

## 2026-11-26: Author block

Final author block: **Abdullah Alruwaili** (spelling corrected from "Alruwili"), Dept. of Cybersecurity, College of Computer Science, Jouf University, Sakaka, Saudi Arabia, with the university e-mail.

- Updated the author block in `paper/main.tex` and recompiled (11 pages); `CS623_SQLi_Paper.pdf` refreshed.
- Rebuilt the Word copy with `paper/tools/build_docx.py --pdf`, which reads the author block from main.tex (11 pages).
- Presentation: the name was replaced in all slides, notes and footers by editing the pptx XML (4 occurrences). This keeps the slide-12 chart fix; the PowerPoint COM text replace failed with a null-reference error. The title slide now shows the department and college. Verified by rendering through PowerPoint.
- Updated README, TECHNICAL_DOCUMENTATION and `paper/tools/build_slides.js`.

## 2026-11-26: Submission package

The required attachments (Source Code, Evaluation Datasets, Result Summaries, Technical Documentation) all existed but were spread across the project tree. `paper/tools/make_submission.py` assembles them into `submission/CS623_SQLi_Submission_Abdullah_Alruwaili/` (+ `.zip`, 2.6 MB, 113 files), with one folder per requirement plus the paper and presentation, and a `README_FIRST.md` that maps each requirement to its folder.

- Excluded: `.venv`, third-party repos (`external/`, listed with commit hashes instead), the 485 MB CodeBERT checkpoint (re-trainable), regenerable sample files, caches, and `experiments/config/local_pg.env`.
- Checks: the real DB password string is not present anywhere in the package (only the `<choose>` placeholder); the unit tests pass and `sqlguard scan` runs from inside `02_Source_Code/`.

## 2026-12-03: Review follow-up, CodeQL baseline, public repository

A review of the submission pointed out that the paper did not link to the code or data, that CodeQL and SonarQube were not run, and that the VS Code extension was not shown.

- **CodeQL baseline.** CodeQL 2.27.6 (`security-extended` suites, Java extracted with `--build-mode=none`) was run on every corpus by `experiments/eval_codeql.py`, with the same scoring protocol as `eval_detection.py`. OWASP Benchmark: taint query `java/sql-injection` TPR 1.0, FPR 0.375, score 0.625; all SQLi rules score 0.108 because `java/concatenated-sql-query` adds 120 false alarms. Real apps: F1 0.909 (misses dvpwa). Synthetic snippets have no imports, so CodeQL resolves almost no sources or sinks (F1 0.054 / 0.0). Benchmark run time 455 s.
- **Finding worth a paragraph.** SQLGuard's 26 Benchmark false positives and CodeQL's 87 are disjoint: CodeQL's come from collections that return a constant element (60) and `switch` on constants (27), SQLGuard's from helper classes in other files. Checked by script before writing it into the paper (a first draft said "61 of 87", which was wrong).
- **Fixer gap found while taking screenshots.** `s = request.args["s"].replace("'", "''")` kept its escaping after the fix, because only `x = x.replace(...)` was recognised. The fixer now strips `.replace` from any escaped definition; new unit test (22 tests pass).
- **VS Code extension.** New `sqlguard.scanOnOpen` setting; real screenshots in `docs/images/` and a figure in the paper.
- **References.** All 32 DOIs resolve in the DOI registry; two redirected URLs were updated.
- **Repository.** Published at https://github.com/i9x0/sqlguard-cs623. The five test projects are git submodules at the pinned commits. Not published: fine-tuned models (CodeBERT is ~500 MB), the course brief, and the local database password. Absolute paths in the tool outputs were rewritten as repository-relative before publishing.
- Paper is now 12 pages (limit 12).

## 2026-12-03: Second review pass

A second review (made against the 25 November PDF) asked for the CodeQL comparison, removal of the "CodeQL was not run" sentence, CodeQL in the README, and a fix for the TypeScript claim. The first three were already in the 3 December version; checked again in the compiled PDF (no "could not run CodeQL", 29 CodeQL mentions, all five Benchmark scores in Table IV).

- **TypeScript claim fixed.** The VS Code extension activated on TypeScript and React files and the pre-commit hook selected `.ts`, but the core only analyses `.py`, `.java` and `.js/.mjs/.cjs`. Removed TypeScript/React from `package.json` (activation events, menus, description), `lib/mapping.js` (language ids and extensions), the message in `extension.js`, both pre-commit scripts, the hook definition, the READMEs and the test fixture; the mapping test now asserts that `.ts`/`.tsx` are not supported.
- **Paper.** One sentence added to the CodeQL comparison: ranked by recall alone CodeQL would come first, so tools must be compared on false-positive rate as well. Still 12 pages.
- **Tests.** `python -m unittest discover -s tests` (22 OK), `npm test` in the extension (23 + 8 passed, also against the real core). Output saved in `docs/TEST_RESULTS.md`.

## 2026-12-03: Third review pass

Checked each point against the pushed commit before changing anything.

- `package.json` of the extension was already clean in the pushed version (no TypeScript in the description, activation events or menus). No change.
- Valid and fixed: the pre-commit hook description still said "Python/Java/JS/TS"; slide 15 and its generator said ".py / .java / .js / .ts files"; the pre-commit example in `integrations/README.md` matched `.ts`; the extension's test fixture and CLI stub still used `.ts`/`SQLI-TS-CONCAT`. The earlier search had looked for "TypeScript" and missed these abbreviations. *Lesson: search for the file extension and abbreviations, not only the language name.*
- README: CodeQL's all-rules score (0.108) now shown next to the taint-query score (0.625).
- `docs/REPRODUCING.md`: expected test count corrected from 21 to 22.
- New `paper/tools/check_deliverables.py` checks that the PDF, the Word copy and the slides agree (page counts, CodeQL numbers, latest paper sentence, repository link, no TypeScript claim, author name). All 11 checks pass: PDF 12 pages, Word copy 12 pages, 17 slides. `paper/tools/run_all_tests.py` runs every suite plus these checks and writes `docs/TEST_RESULTS.md`.

## 2026-12-03: Fourth review pass

The review repeated three points that were already live (hook description, 22 tests, CodeQL 0.108 in the README); it was most likely reading a cached copy of the repository, so the fixes were re-checked against the raw files of the pinned commit. New and fixed: `docs/REPRODUCING.md` now lists CodeQL's taint-query result (0.625) and all-rules result (0.1078) on separate rows; the README states both side by side.
