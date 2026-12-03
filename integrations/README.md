# SQLGuard integrations: the DevSecOps pipeline

SQLGuard finds SQL injection with a hybrid static + ML detector and proposes
automatic fixes. The integrations here run the same core at three points of
the development lifecycle. Each later point is a stricter gate than the one
before it, so a vulnerability is cheapest to fix at the point where it is
first seen:

1. **IDE (shift-left).** Feedback appears while the code is being written, and fixes are one click away.
2. **Pre-commit gate.** Vulnerable code cannot enter the local history.
3. **CI/CD SARIF gate.** This is the authoritative check. It runs on every push and merge request, results are published to the platform's security views, and the build fails on high-severity findings.

```
  developer workstation                                     shared infrastructure
 ┌──────────────────────────────────────────────┐        ┌──────────────────────────────────────────┐
 │                                              │        │                                          │
 │  (1) IDE: shift-left                         │        │  (3) CI/CD SARIF gate                    │
 │  ┌────────────────────────────────────────┐  │        │  ┌────────────────────────────────────┐  │
 │  │ VS Code + vscode-sqlguard              │  │        │  │ GitHub Actions / GitLab CI         │  │
 │  │  save ─► scan file (debounced)         │  │        │  │  checkout ─► pip install           │  │
 │  │  squiggles + hybrid/static/ml scores   │  │        │  │  scan . --format sarif ──┐         │  │
 │  │  Quick Fix ─► parameterized query      │  │        │  │  scan . --format json    │         │  │
 │  └───────────────────┬────────────────────┘  │        │  │            │             ▼         │  │
 │                      │ git add               │        │  │            │   code scanning /     │  │
 │                      ▼                       │        │  │            │   artifacts, MR       │  │
 │  (2) pre-commit gate                         │  push  │  │            ▼   Code Quality        │  │
 │  ┌────────────────────────────────────────┐  │ ─────► │  │   sqlguard_gate.py --fail-on high  │  │
 │  │ staged .py/.java/.js only             │  │        │  │      │                    │        │  │
 │  │ export index ─► scan ─► findings?      │  │        │  │   pass ─► merge     fail ─► block  │  │
 │  │   no  ─► commit                        │  │        │  └────────────────────────────────────┘  │
 │  │   yes ─► BLOCK (+ auto-fix hint)       │  │        │                                          │
 │  └────────────────────────────────────────┘  │        └──────────────────────────────────────────┘
 └──────────────────────────────────────────────┘

      all three call the same core:  python -m sqlguard scan <path> --format json|sarif
                                     python -m sqlguard fix  <file> --write
```

| Stage | Location | Scope | Blocks on | Output |
|---|---|---|---|---|
| IDE | `vscode-sqlguard/` | current file on save, or the workspace on demand | never blocks; it informs | diagnostics, Quick Fixes, status bar count |
| Pre-commit | `pre-commit/` | staged `.py/.java/.js` files (index content) | any finding, configurable | terminal report with fix hints |
| CI/CD | `ci/` | whole repository | severity >= `high`, configurable | SARIF 2.1.0, JSON, GitHub annotations and summary, GitLab Code Quality |

## How the stages share one contract

All integrations call the core CLI through `PYTHONPATH=<root>/src`, or a
pip-installed `sqlguard`, and rely only on this behavior:

- `scan <path> --format json` prints `{"tool","version","findings":[...]}` on **stdout**. Lines are 1-based and columns 0-based.
- `scan <path> --format sarif` prints SARIF 2.1.0 on stdout.
- Exit code `0` means no findings, `1` means findings, `2` means error.
- `fix <file> --write` rewrites the file with every fix applied.

Because Python itself exits with code `1` when it cannot import
`sqlguard`, every integration treats "exit 1 without a parseable report" as a
scanner error, not as "findings". A misconfigured scanner can never pass
silently.

---

## 1. IDE: VS Code extension

Plain JavaScript, no dependencies, no build step. See
[`vscode-sqlguard/README.md`](vscode-sqlguard/README.md).

```powershell
code --extensionDevelopmentPath="$PWD\integrations\vscode-sqlguard" .
```

Features: diagnostics with mapped severity (high = Error, medium = Warning,
low = Information) and scores in the hover, one Quick Fix per finding with a
`fix`, **SQLGuard: Fix All in File**, debounced scan on save, a status bar
finding count, and an output channel for CLI errors. Settings:
`sqlguard.pythonPath`, `sqlguard.srcPath`, `sqlguard.threshold`,
`sqlguard.scanOnSave`.

Tests, run from `vscode-sqlguard/`: `node test/parse.test.js` covers the
mapping, and `node test/cli.test.js` covers spawning, exit codes and fix
against the contract stub.

## 2. Pre-commit gate

The gate scans the staged version of each changed source file. It exports
the index into a temp directory, so what gets scanned is exactly what will be
committed, even when the working copy differs. One scanner process covers all
the files.

**Plain git hook (bash: Linux, macOS, Git Bash):**

```bash
cp integrations/pre-commit/sqlguard-pre-commit.sh .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

**Plain git hook (PowerShell).** Git for Windows runs hooks with `sh`, so the
hook file is a two-line shim:

```sh
#!/bin/sh
exec pwsh -NoProfile -File integrations/pre-commit/sqlguard-pre-commit.ps1 "$@"
```

**pre-commit framework.** In this repo, add the following to `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: local
    hooks:
      - id: sqlguard
        name: SQLGuard SQL-injection gate
        entry: integrations/pre-commit/sqlguard-pre-commit.sh
        language: script
        files: '\.(py|java|js|mjs|cjs)$'
        require_serial: true
```

`pre-commit/.pre-commit-hooks.yaml` holds the same hooks (bash and
PowerShell variants) for publishing SQLGuard as a hooks repository. Copy that
file to the repository root for that use.

| Variable | Default | Effect |
|---|---|---|
| `SQLGUARD_PYTHON` | `<repo>/.venv`, then `python3`/`python` | interpreter |
| `SQLGUARD_SRC` | `<repo>/src` if `src/sqlguard` exists | added to `PYTHONPATH` |
| `SQLGUARD_MIN_SEVERITY` | `low` | lowest severity that blocks |
| `SQLGUARD_THRESHOLD` | `0` | ignore findings with `hybrid_score` below this |
| `SQLGUARD_FAIL_OPEN` | unset | `1` allows the commit when the scanner itself errors (default: block) |
| `SQLGUARD_SKIP` | unset | `1` skips the check (or use `git commit --no-verify`) |

Example of a blocked commit:

```
SQLGuard: 1 possible SQL injection(s) in staged files:
  app/db.py:12:5  [HIGH] SQLI-PY-FSTRING  SQL query built with an f-string from user input
      hybrid=0.89 static=0.90 ml=0.87 decision=vulnerable
      fix available: Use a parameterized query

  auto-fix: python -m sqlguard fix app/db.py --write   (then re-stage the file)
Commit blocked. Fix the findings, or bypass with: git commit --no-verify
```

## 3. CI/CD SARIF gate

- **GitHub Actions:** copy `ci/github-actions-sqlguard.yml` to
  `.github/workflows/sqlguard.yml`. The workflow sets up Python 3.10,
  installs `requirements.txt`, runs
  `python -m sqlguard scan . --format sarif > sqlguard.sarif`, uploads it with
  `github/codeql-action/upload-sarif` (results appear in the Security tab and
  as PR annotations), keeps the SARIF and JSON reports as artifacts, and then
  runs the gate. Private repositories need GitHub Advanced Security for the
  upload. Fork PRs skip the upload failure without failing the job.
- **GitLab CI:** `include: [{ local: integrations/ci/gitlab-ci-sqlguard.yml }]`.
  It runs the same scans, keeps `sqlguard.sarif` as an artifact, and turns the
  findings into a Code Quality report (`gl-code-quality-report.json`), because
  GitLab does not read SARIF. The findings then show in the merge request.
- **Gate:** `ci/sqlguard_gate.py` uses only the standard library. It reads
  the JSON report and exits `1` when a finding has severity
  >= `--fail-on` (default `high`), and `2` when the report is missing or
  unreadable. Change the level with the `SQLGUARD_FAIL_ON` variable in either
  pipeline. Medium and low findings are still reported and uploaded, but they
  do not fail the build.

The JSON report drives the gate because the contract defines severity
precisely there. The SARIF report drives the platform UI. As a result the
pipeline scans twice. Once the core guarantees a fixed severity-to-SARIF
mapping, the gate could read SARIF instead and the second scan could go.

## Files

```
integrations/
├── README.md                          this file
├── vscode-sqlguard/                   (1) IDE extension
│   ├── package.json  extension.js  README.md  .vscodeignore
│   ├── lib/mapping.js                 pure JSON -> diagnostic mapping (no vscode import)
│   ├── lib/cli.js                     CLI invocation / process handling
│   └── test/                          parse.test.js, cli.test.js, fixture.json, stub/ (contract stub)
├── pre-commit/                        (2) commit gate
│   ├── .pre-commit-hooks.yaml
│   ├── sqlguard-pre-commit.sh
│   └── sqlguard-pre-commit.ps1
└── ci/                                (3) pipeline gate
    ├── github-actions-sqlguard.yml
    ├── gitlab-ci-sqlguard.yml
    └── sqlguard_gate.py
```
