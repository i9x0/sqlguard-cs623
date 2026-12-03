# Test results

Run on 2026-12-03 on Windows 10, Python 3.10.11, Node v26.14.0.

| Suite | Command | Exit code |
|---|---|---|
| Core unit tests | `python -m unittest discover -s tests -v` | 0 |
| VS Code extension (contract stub) | `npm test` | 0 |
| VS Code extension against the real core | `npm test  (with SQLGUARD_TEST_PYTHON and SQLGUARD_TEST_REAL_SRC set)` | 0 |
| Smoke test of the command-line tool | `python -m sqlguard scan tests/samples   (PYTHONPATH=src)` | 1 |
| Consistency of the paper (PDF), Word copy and slides | `python paper/tools/check_deliverables.py` | 0 |

Exit code 0 means every test passed. For the smoke test, exit code 1 is the expected result: it means findings were reported (the sample file is deliberately vulnerable).

## Core unit tests

Command (from `repository root`): `python -m unittest discover -s tests -v`

```text
test_scan_sample_dir (test_sqlguard.TestEngine) ... ok
test_expression_escape_is_dropped (test_sqlguard.TestEscapingRemoval) ... ok
test_concat_statement (test_sqlguard.TestJava) ... ok
test_constant_condition (test_sqlguard.TestJava) ... ok
test_list_model (test_sqlguard.TestJava) ... ok
test_prepared_statement_fix (test_sqlguard.TestJava) ... ok
test_fix (test_sqlguard.TestJavaScript) ... ok
test_placeholder_safe (test_sqlguard.TestJavaScript) ... ok
test_template_literal (test_sqlguard.TestJavaScript) ... ok
test_allowlist_guard (test_sqlguard.TestPython) ... ok
test_fix_is_correct_and_blocks_attack (test_sqlguard.TestPython) ... ok
test_fstring_source (test_sqlguard.TestPython) ... ok
test_int_cast_sanitizes (test_sqlguard.TestPython) ... ok
test_overwrite_kills_taint (test_sqlguard.TestPython) ... ok
test_parameterized_safe (test_sqlguard.TestPython) ... ok
test_blocks_tautology_and_allows_benign (test_sqlguard.TestRuntimeGuard) ... ok
test_learn_mode (test_sqlguard.TestRuntimeGuard) ... ok
test_skeleton (test_sqlguard.TestRuntimeGuard) ... ok
test_no_control_characters (test_sqlguard.TestSourceHygiene)
Regression: patch scripts once wrote literal backspaces instead of regex \b. ... ok
test_identifier (test_sqlguard.TestSqlFrag) ... ok
test_like_wildcards (test_sqlguard.TestSqlFrag) ... ok
test_quoted_value (test_sqlguard.TestSqlFrag) ... ok

----------------------------------------------------------------------
Ran 22 tests in 2.356s

OK
```

## VS Code extension (contract stub)

Command (from `integrations/vscode-sqlguard`): `npm test`

```text
> sqlguard@1.0.0 test
> node test/parse.test.js && node test/cli.test.js

SQLGuard mapping tests
  ok   mapping module does not depend on vscode
  ok   parseCliOutput parses the fixture
  ok   parseCliOutput tolerates BOM and banner noise around JSON
  ok   parseCliOutput rejects empty, non-JSON and findings-less output
  ok   interpretRun: exit 0/1 ok, exit 2 and others are errors
  ok   interpretRun flags exit 0 with findings as a warning but keeps results
  ok   severity mapping
  ok   findingToDiagnostic converts 1-based lines to 0-based, keeps 0-based columns
  ok   message shows hybrid, static and ml scores plus decision and fix hint
  ok   non-numeric scores render as n/a
  ok   missing end position extends to end of line
  ok   zero-width range is widened to end of line
  ok   multi-line range is preserved
  ok   fixToEdit: single-line fix, trailing newline dropped
  ok   fixToEdit: multi-line fix keeps inner newlines
  ok   fixToEdit rejects invalid fixes
  ok   mapReport groups by file (case/slash-insensitive on Windows) and applies threshold
  ok   mapReport with threshold 0 keeps everything
  ok   mapReport keeps findings without numeric hybrid_score (fail safe)
  ok   mapReport skips malformed entries and tolerates missing findings
  ok   normalizePath leaves POSIX paths alone and folds Windows paths
  ok   diagnosticKey is stable
  ok   isSupportedFile

23 passed, 0 failed
SQLGuard CLI runner tests (contract stub)
  ok   buildInvocation sets -m sqlguard, PYTHONPATH, cwd and UTF-8 env
  ok   expandVariables handles ${workspaceFolder} and relative srcPath
  ok   scan of a vulnerable file -> exit 1, findings mapped
  ok   scan of a clean file -> exit 0, no findings
  ok   missing path -> exit 2 reported as error with stderr details
  ok   missing interpreter -> graceful error, no throw
  ok   cancel() kills the run and resolves as cancelled
  ok   fix --write rewrites the file, rescan is clean

8 passed, 0 failed
```

## VS Code extension against the real core

Command (from `integrations/vscode-sqlguard`): `npm test  (with SQLGUARD_TEST_PYTHON and SQLGUARD_TEST_REAL_SRC set)`

```text
> sqlguard@1.0.0 test
> node test/parse.test.js && node test/cli.test.js

SQLGuard mapping tests
  ok   mapping module does not depend on vscode
  ok   parseCliOutput parses the fixture
  ok   parseCliOutput tolerates BOM and banner noise around JSON
  ok   parseCliOutput rejects empty, non-JSON and findings-less output
  ok   interpretRun: exit 0/1 ok, exit 2 and others are errors
  ok   interpretRun flags exit 0 with findings as a warning but keeps results
  ok   severity mapping
  ok   findingToDiagnostic converts 1-based lines to 0-based, keeps 0-based columns
  ok   message shows hybrid, static and ml scores plus decision and fix hint
  ok   non-numeric scores render as n/a
  ok   missing end position extends to end of line
  ok   zero-width range is widened to end of line
  ok   multi-line range is preserved
  ok   fixToEdit: single-line fix, trailing newline dropped
  ok   fixToEdit: multi-line fix keeps inner newlines
  ok   fixToEdit rejects invalid fixes
  ok   mapReport groups by file (case/slash-insensitive on Windows) and applies threshold
  ok   mapReport with threshold 0 keeps everything
  ok   mapReport keeps findings without numeric hybrid_score (fail safe)
  ok   mapReport skips malformed entries and tolerates missing findings
  ok   normalizePath leaves POSIX paths alone and folds Windows paths
  ok   diagnosticKey is stable
  ok   isSupportedFile

23 passed, 0 failed
SQLGuard CLI runner tests (real core at <repo>\src)
  ok   buildInvocation sets -m sqlguard, PYTHONPATH, cwd and UTF-8 env
  ok   expandVariables handles ${workspaceFolder} and relative srcPath
  ok   scan of a vulnerable file -> exit 1, findings mapped
  ok   scan of a clean file -> exit 0, no findings
  ok   missing path -> exit 2 reported as error with stderr details
  ok   missing interpreter -> graceful error, no throw
  ok   cancel() kills the run and resolves as cancelled
  ok   fix --write rewrites the file, rescan is clean

8 passed, 0 failed
```

## Smoke test of the command-line tool

Command (from `repository root`): `python -m sqlguard scan tests/samples   (PYTHONPATH=src)`

```text
<repo>\tests\samples\py_mixed.py:7:5: [HIGH] SQLI-PY-FSTRING hybrid=0.89 static=0.82 ml=0.96 vulnerable
    SQL query passed to cur.execute() is built with an f-string from function parameter(s) (uid). Use a parameterized query.
    fix: Rewrote the query with 1 bound parameter(s) (qmark style); the driver now sends data separately from SQL code.
      |     cur.execute('SELECT * FROM users WHERE id = ?', (uid,))
<repo>\tests\samples\py_mixed.py:15:5: [HIGH] SQLI-PY-CONCAT hybrid=0.97 static=0.95 ml=0.99 vulnerable
    SQL query passed to conn.execute() is built with string concatenation from user-controlled input (request.form, request.form.get). Use a parameterized query.
    fix: Rewrote the query with 2 bound parameter(s) (qmark style); the driver now sends data separately from SQL code.
      |     q = 'SELECT * FROM users WHERE name = ? AND pw = ?'
      |     conn = sqlite3.connect("x.db")
      |     conn.execute(q, (name, pw))
<repo>\tests\samples\py_mixed.py:25:5: [HIGH] SQLI-PY-IDENTIFIER hybrid=0.94 static=0.95 ml=0.93 vulnerable
    SQL query passed to conn.execute() is built with string formatting (.format / String.format) from user-controlled input (request.args.get). The value is used as an SQL identifier/keyword, which cannot be parameterized: use an allow-list.
    fix: Identifier(s) col cannot be bound as parameters; added a strict identifier check (allow-list pattern).
      |     if not str(col).isidentifier():
      |         raise ValueError("invalid SQL identifier")
      |     conn.execute("SELECT * FROM users ORDER BY {} DESC".format(col))
<repo>\tests\samples\py_mixed.py:29:5: [HIGH] SQLI-PY-PERCENT hybrid=0.95 static=0.90 ml=0.99 vulnerable
    SQL query passed to conn.execute() is built with Python %-formatting (not driver parameters) from user-controlled input (request.args). Manual quote escaping was detected; escaping is bypassable and not a substitute for parameters. Use a parameterized query.
    fix: Rewrote the query with 1 bound parameter(s) (qmark style); the driver now sends data separately from SQL code. Removed manual quote escaping of s (bound parameters must not be pre-escaped).
      |     s = request.args["s"]
      |     conn.execute('SELECT * FROM t WHERE a = ?', (s,))
<repo>\tests\samples\py_mixed.py:40:5: [HIGH] SQLI-PY-CONCAT hybrid=0.89 static=0.95 ml=0.83 vulnerable
    SQL query passed to conn.execute() is built with string concatenation from user-controlled input (request.args). Use a parameterized query.

5 finding(s) in 1 file(s), 41 lines, 9 SQL sink(s) analysed in 0.02s  [ml=tfidf]
```

## Consistency of the paper (PDF), Word copy and slides

Command (from `repository root`): `python paper/tools/check_deliverables.py`

```text
| Check | Result | Detail |
|---|---|---|
| PDF has 8-12 pages | pass | 12 pages |
| Word copy (rendered by Word) has 8-12 pages | pass | 12 pages |
| Old 'CodeQL was not run' wording absent (PDF / Word) | pass |  |
| CodeQL taint score 0.625 in PDF / Word / slides | pass |  |
| CodeQL all-rules score 0.108 in PDF / Word / slides | pass |  |
| CodeQL real-app F1 0.909 in PDF / Word / slides | pass |  |
| Latest paper sentence present in PDF and Word | pass |  |
| Repository link present in PDF and Word | pass |  |
| Results file agrees (taint 0.625, all 0.1078, apps 0.9091) | pass |  |
| No TypeScript claim in slides | pass |  |
| Author name in slides | pass | 17 slides |
```
