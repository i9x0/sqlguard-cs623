# SQLGuard: Technical Documentation

Version 1.0.0 · CS623 project · Abdullah Alruwaili

## 1. Purpose and scope

SQLGuard detects SQL injection (CWE-89) in Python, Java and JavaScript (Node.js) code at development time, proposes or applies an automatic fix, and optionally protects a running application by inspecting every SQL statement before it is executed. It is a research prototype built for the CS623 project brief (AI-driven secure programming framework; IDE plugin or middleware filter; PostgreSQL/MySQL back-ends).

Out of scope: PHP, stored-procedure bodies (PL/SQL, T-SQL), whole-program (cross-file) analysis, NoSQL injection.

## 2. Architecture

```
               ┌──────────────────────────── development time ─────────────────────────────┐
 source file ─►│ front-end (per language)                                                   │
               │   parse → walk functions → taint environment → find SQL sinks              │
               │   for each sink: construction kind, taint level, identifier context,       │
               │                  backward program slice, static score s                    │
               │        │                                   │                               │
               │        │ slice                             │ s                             │
               │        ▼                                   ▼                               │
               │   ML scorer m = P(vuln | slice)     hybrid  h = s            if SQL is constant/parameterized
               │   (TF-IDF+LR default, CodeBERT opt.)        h = w·s+(1-w)·m  otherwise (w = 0.5)
               │                                         decision: h ≥ 0.5                 │
               │                                             │                             │
               │   fixer: parts → placeholder template + params (or allow-list guard)      │
               │   output: text / JSON / SARIF 2.1.0                                       │
               └───────────────────────────────────────────────────────────────────────────┘
                 consumers: VS Code extension · pre-commit hook · CI (GitHub / GitLab)

               ┌──────────────────────────────── run time ─────────────────────────────────┐
 app ─ SQL ───►│ GuardedConnection.cursor().execute(sql)                                    │
               │   skeleton(sql) in learned allow-list? → allow (≈5 µs)                     │
               │   else lexical heuristics on literal-masked SQL + ML on masked SQL         │
               │   block (enforce) / log (monitor) / record (learn)                         │
               └──────────────────────────────── DB driver (psycopg2, sqlite3, pymysql…) ───┘
```

## 3. Static front-ends

All three share the same model (`models.SinkSite`) and scoring (`models.static_score_for`).

### 3.1 Taint lattice

| Level | Meaning | Example |
|---|---|---|
| 0 none | constants only | `"users"`, module-level constant |
| 1 sanitized | passed through a cast/validator | `int(x)`, `Integer.parseInt(x)`, allow-list guard |
| 2 unknown | non-constant of unknown origin | return value of an unknown call, attribute |
| 3 param | function parameter | `def f(conn, name)` |
| 4 source | direct user input | `request.args`, `request.getParameter`, `req.query`, `input()` |

Propagation: assignments, string operations, containers, builders, local helper functions (summaries). Strong update in straight-line code; weak (merging) update inside branches and loops, so a variable overwritten with a constant on every path loses its taint.

### 3.2 Construction kinds

`constant`, `parameterized`, `concat`, `fstring`, `format`, `percent` (Python `%` formatting, not driver parameters), `template` (JS), `builder` (`+=`, `StringBuilder`, `join`), `unknown`.

### 3.3 Static score

| construction \ taint | none | sanitized | unknown | param | source |
|---|---|---|---|---|---|
| constant / parameterized | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 |
| unresolved (`unknown`) | 0.05 | 0.10 | 0.35 | 0.55 | 0.75 |
| dynamic | 0.08 | 0.22 | 0.50 | 0.82 | 0.95 |

Adjustments: identifier context with taint ≥ param → at least 0.88; quote escaping detected → message warns that escaping is not a defence.

### 3.4 Language specifics

* **Python** (`analyzers/python_analyzer.py`): stdlib `ast`; sinks `execute`, `executemany`, `executescript`, Django `raw`/`extra`/`RawSQL`, SQLAlchemy `text`/`exec_driver_sql`, pandas `read_sql`, asyncpg `fetch*`; sources Flask/Django/FastAPI/Tornado request objects, `input`, `sys.argv`, `os.environ`; validation guards `if not x.isdigit(): raise`, `if x not in ALLOWED: raise`; constant `if` conditions are folded.
* **Java** (`analyzers/java_analyzer.py`): `javalang` AST; constant folding of conditions, ternaries and `switch` selectors (including `String.charAt`); abstract models of `List`/`Map`/arrays/`StringBuilder`; per-parameter summaries of methods in the same file (inner classes included); sinks JDBC (`Statement.execute*`, `addBatch`, `prepareStatement`, `prepareCall`), Spring `JdbcTemplate`, JPA/Hibernate `createQuery`/`createNativeQuery`; sources servlet requests (incl. cookies, headers, parameter maps) and Spring `@RequestParam`-style annotations.
* **JavaScript** (`analyzers/js_analyzer.py`): `esprima` AST; closures inherit the enclosing environment (Express callbacks); sinks mysql/mysql2/pg/sqlite3 `query`/`all`/`run`…, `sequelize.query`, knex `raw`/`whereRaw`…, postgres.js `unsafe`; sources `req.query/body/params/cookies/headers`. Requires ES2017 syntax (no optional chaining; this is a parser limitation).

### 3.5 Program slices

The ML input for a sink is: the enclosing function signature + all statements that (transitively) define variables used in the SQL argument + control statements (`if`/`switch`/`while`) that test those variables + the sink statement. Identifiers are abstracted (`ID`), API names, SQL keywords and punctuation are kept (`ml.normalize`).

## 4. Machine-learning component

* Classical: union of token 1–3-gram TF-IDF (normalized code) and character 3–5-gram TF-IDF; Logistic Regression (default, shipped as `src/sqlguard/resources/tfidf_lr.joblib`), calibrated Linear SVM, Random Forest.
* Transformer: `microsoft/codebert-base` fine-tuned 3 epochs, lr 2e-5, batch 16, max 256 tokens, fp16 (`models/codebert-sqli`, not shipped in the package because of its size; select with `--ml codebert`).
* Training data: `data/synthetic/units.jsonl` (7,800 sink slices from 65 template families, 10 families held out).

## 5. Hybrid fusion

`h = s` when the SQL text is constant or parameterized (the static result is certain), otherwise `h = w·s + (1−w)·m` with `w = 0.5`; decision threshold 0.5. Configurable in `src/sqlguard/resources/hybrid.json` or with `--threshold`.

## 6. Automatic prevention (fixers)

`sqlfrag.parameterize` scans the reconstructed SQL text with value markers:

* a marker inside a quoted literal → the whole literal becomes one placeholder, the parameter is the concatenation of the literal's fixed text and the value (`'%' + q + '%'` for LIKE);
* a bare marker in value position → placeholder;
* a marker in identifier position (after `ORDER BY`, `FROM`, `SELECT`, before `ASC/DESC`…) → cannot be bound → a strict identifier check is inserted (`str(x).isidentifier()`, Java/JS regex `[A-Za-z_][A-Za-z0-9_]*`), per OWASP's allow-list advice;
* `IN (...)` lists built from strings and adjacent values → no automatic fix (reported only).

Placeholder style follows the driver: `?` (sqlite3, mysql JS, sequelize, knex, JDBC), `%s` (psycopg2, pymysql, Django), `$n` (asyncpg, node-postgres), `:pN` (SQLAlchemy `text`, JPA). Java `Statement` sinks are rewritten to `PreparedStatement` + `setObject` (the connection is taken from `conn.createStatement()` or `stmt.getConnection()`); `JdbcTemplate` calls receive bind arguments; JPA queries receive `setParameter`. Manual quote escaping of a value that becomes a parameter is removed to avoid double escaping. Every patched file is re-parsed and re-scanned before it is accepted.

## 7. Runtime protection layer

`runtime/guard.py`:

1. `skeleton(sql)`: literals, numbers and placeholders → `?`, whitespace collapsed, lower-cased, `IN` lists collapsed. In *learn* mode skeletons of legitimate traffic are recorded; a known skeleton is allowed immediately.
2. Ten lexical heuristics (tautology, `UNION SELECT`, stacked statements, comments, time delays, catalog probing, error-based functions, inline-comment obfuscation, `CHAR()` encoding, boolean probes) evaluated on the **literal-masked** query so that benign data inside a string literal never triggers them; plus quote imbalance.
3. Character 1–4-gram TF-IDF + Logistic Regression on the same masked view (`ml_view`).
4. Unknown skeletons lower the blocking threshold by 0.1.

`GuardedConnection(conn, guard, mode)` wraps any DB-API 2.0 connection; `mode` ∈ `learn | monitor | enforce`; blocked queries raise `SQLInjectionBlocked`; events are kept in `conn.events`.

## 8. Interfaces

* CLI: see `README.md`. JSON report fields: `file, line, col, end_line, end_col, language, rule_id, severity, message, static_score, ml_score, hybrid_score, decision, construction, taint, taint_sources, fix{start_line,end_line,replacement,explanation,kind}`.
* SARIF 2.1.0 with `fixes` objects and repo-relative URIs (`--base`).
* Integrations (`integrations/README.md`): VS Code extension (diagnostics + Quick Fix + scan on save), pre-commit hook (scans the staged version of files), GitHub Actions / GitLab CI templates with a severity gate (`sqlguard_gate.py`).

## 9. Testing

`tests/test_sqlguard.py` (unittest): parameterization rules, taint semantics (casts, overwrites, guards, constant folding, collections), fix correctness including an executed SQLite attack, JS/Java fixes, runtime guard blocking and learning, engine end-to-end, and a source-hygiene check (no control characters).

## 10. Known limitations

* Intra-file analysis only: flows through helper classes in other files (e.g. OWASP Benchmark `SeparateClassRequest`, `ThingInterface`) are approximated conservatively, which causes most remaining false positives.
* The synthetic training corpus was written by the same author as the analyzer rules; synthetic results are therefore optimistic and are reported separately from real-code results.
* ML trained only on synthetic slices transfers poorly to OWASP Benchmark (domain shift); it becomes useful when some in-domain labelled slices are added.
* Java `addBatch`, string-built `IN` lists and conditionally built queries are detected but not auto-fixed.
* Runtime heuristics were refined on the generated query corpus; the ML-only and held-out-family numbers are the better generalization estimates.
