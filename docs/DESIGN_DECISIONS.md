# Design decisions

| # | Decision | Rationale |
|---|----------|-----------|
| 1 | Tool name **SQLGuard**; package `src/sqlguard` | Short and descriptive |
| 2 | Languages: Python (full AST taint + auto-fix), Java and JavaScript (parser-based taint + auto-fix for common patterns) | The brief allows Python/Java/JS, and real benchmarks exist for all three |
| 3 | Training data is synthetic, template-generated code in 3 languages. Real projects (OWASP Benchmark, vulpy, dvpwa, pygoat, DVNA) are used **only for testing** | Avoids train/test leakage and matches the brief ("test on open-source projects with known SQLi") |
| 4 | ML models: TF-IDF + LogReg / Linear SVM / Random Forest, and fine-tuned CodeBERT (GPU) | The brief lists scikit-learn and CodeBERT |
| 5 | Baselines: Bandit (B608), Semgrep registry rules, CodeQL 2.27.6 (`security-extended` suites, Java extracted with `--build-mode=none`), and a keyword "manual grep review" baseline. SonarQube is discussed, not run | These cover pattern linting, open-source rule matching, whole-program taint analysis and manual review. CodeQL runs locally from its CLI bundle and needs no build, so it reads the same source as SQLGuard. SonarQube needs a server installation |
| 6 | Runtime layer: a DB-API connection wrapper (learn, then enforce) tested on PostgreSQL 16 (Docker) and SQLite | The brief says "optionally integrate a runtime protection layer" and targets PostgreSQL |
| 7 | Added the small pip parsers `javalang` and `esprima` for Java/JS ASTs | Same kind of dependency as the other pip libraries |
| 8 | Hybrid fusion gated by static certainty, w = 0.5, threshold 0.5 (chosen a priori; sensitivity in Fig. 3) | Stops ML from overriding constant/parameterized SQL and limits the damage a mismatched model can do |
| 9 | Runtime ML and heuristics run on the literal-masked query | Benign data that looks like an attack (escaped payloads) must not be blocked |
| 10 | Report synthetic results separately and treat real-code results as the main evidence; disclose the dev/test overlap on the Benchmark | The same author wrote the generator and the rules |
| 11 | CodeQL was added as a baseline on 2026-12-03 (`experiments/eval_codeql.py`, same datasets and matching rules as the other baselines; on the Benchmark both "all SQLi rules" and the taint query `java/sql-injection` alone are reported). SonarQube is discussed but not run | The CodeQL bundle and its databases live outside the project (`~/tools`), so adding it needed only the new evaluation script. The taint query is also reported alone because the pattern query `java/concatenated-sql-query` adds only false positives on the Benchmark (120 safe files, no vulnerable one) and would understate CodeQL's taint analysis. SonarQube needs a server |
