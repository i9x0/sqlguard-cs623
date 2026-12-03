# SQLGuard for VS Code

Shows SQLGuard's SQL-injection findings in the editor while you write code.
It runs the SQLGuard core (`python -m sqlguard`), turns its JSON into
diagnostics (squiggles and Problems-panel entries), and offers a Quick Fix
whenever a finding comes with an automatic fix.

The extension is plain JavaScript with no dependencies. There is nothing to
`npm install` and no build step.

## Screenshots

These were taken on the demo workspace in `examples/vscode-demo/` (the same
file as `tests/samples/py_mixed.py`).

Findings are underlined as soon as the file is opened (`sqlguard.scanOnOpen`):

![Findings in the editor](../../docs/images/vscode_1_findings.png)

Each entry in the Problems panel shows the hybrid, static and ML scores and
whether a fix is available:

![Problems panel](../../docs/images/vscode_2_problems_panel.png)

The Quick Fix menu offers the rewrite for one finding or for the whole file:

![Quick Fix](../../docs/images/vscode_3_quick_fix.png)

After the fix, line 29 uses a bound parameter, the manual quote escaping on
line 28 is gone, and the finding count drops from 5 to 4:

![After the fix](../../docs/images/vscode_4_after_fix.png)

## Features

| Feature | Details |
|---|---|
| Diagnostics | One diagnostic per finding. `high` maps to Error, `medium` to Warning, `low` to Information. The hover text shows the message, `hybrid / static / ml` scores, the decision, and the fix explanation. |
| Quick Fix | Every finding with a `fix` gets a lightbulb action that replaces lines `start_line..end_line` with `replacement`. The edit goes through VS Code's normal undo. |
| Fix All in File | Runs `python -m sqlguard fix <file> --write`, then scans the file again. |
| Scan on save | Debounced, so several fast saves cause one scan. A new scan of a file cancels the one still running for it. |
| Status bar | `SQLGuard: N` shows the number of findings. Click it to open the Problems panel. It shows a spinner while scanning and a warning when the CLI fails. |
| Error handling | CLI failures (exit code 2, a missing Python, bad JSON, a timeout) go to the **SQLGuard** output channel and never show up as fake diagnostics. |

### Commands (Command Palette, `Ctrl+Shift+P`)

- **SQLGuard: Scan Current File**
- **SQLGuard: Scan Workspace**
- **SQLGuard: Fix All in File**
- SQLGuard: Show Output, and SQLGuard: Clear Findings

### Settings

| Setting | Default | Meaning |
|---|---|---|
| `sqlguard.pythonPath` | `""` | Python interpreter. If empty, the extension uses `<workspace>/.venv` (or `venv`) when it exists, and `python` from PATH otherwise. |
| `sqlguard.srcPath` | `${workspaceFolder}/src` | Folder that contains the `sqlguard` package. It is put at the front of `PYTHONPATH`. Clear it if SQLGuard is pip-installed. |
| `sqlguard.cwd` | `""` | Working directory for the CLI. Empty means the workspace folder. |
| `sqlguard.threshold` | `0.5` | Hide findings with `hybrid_score` below this value. Changing it re-filters at once, without a new scan. |
| `sqlguard.scanOnSave` | `true` | Scan supported files when they are saved. |
| `sqlguard.scanOnOpen` | `false` | Also scan supported files when they are opened. |
| `sqlguard.debounceMs` | `600` | Delay between a save and the scan it starts. |
| `sqlguard.timeoutMs` | `120000` | Stop a scan or fix that runs longer than this. |

All path settings accept `${workspaceFolder}`, `${userHome}` and `${env:NAME}`.

## Requirements

- VS Code 1.80 or later
- Python 3.10 or later, with the SQLGuard core and its requirements installed
  (`pip install -r requirements.txt` in the project root)

## Run it (development mode, nothing to install)

From the project root:

```powershell
code --extensionDevelopmentPath="$PWD\integrations\vscode-sqlguard" .
```

```bash
code --extensionDevelopmentPath="$(pwd)/integrations/vscode-sqlguard" .
```

This opens an Extension Development Host window with SQLGuard loaded and the
project open. Open a `.py`, `.java`, `.js` or `.ts` file and save it, or run
**SQLGuard: Scan Current File**.

When the project folder is the workspace, the defaults already work: the
interpreter is `.venv\Scripts\python.exe` if it exists, and `PYTHONPATH` gets
`<root>\src`. For any other workspace, set these two values in that
workspace's `.vscode/settings.json`:

```json
{
  "sqlguard.pythonPath": "C:\\Users\\you\\CS623_SQLi_Project\\.venv\\Scripts\\python.exe",
  "sqlguard.srcPath": "C:\\Users\\you\\CS623_SQLi_Project\\src"
}
```

To debug the extension itself, open `integrations/vscode-sqlguard` in VS Code
and press `F5`. Choose "VS Code Extension Development" if VS Code asks.

## Install it permanently (no vsce, no download)

An unpacked extension folder works when it is copied into the user extensions
directory:

```powershell
Copy-Item -Recurse integrations\vscode-sqlguard "$env:USERPROFILE\.vscode\extensions\cs623.sqlguard-1.0.0"
```

```bash
cp -r integrations/vscode-sqlguard ~/.vscode/extensions/cs623.sqlguard-1.0.0
```

Restart VS Code afterwards. To remove the extension, delete that folder.

## Tests

```bash
cd integrations/vscode-sqlguard
node test/parse.test.js   # pure JSON-to-diagnostic mapping (lib/mapping.js), no Python needed
node test/cli.test.js     # spawn, exit codes, fix: run against the contract stub in test/stub
```

To run `cli.test.js` against the real core instead of the stub:

```powershell
$env:SQLGUARD_TEST_REAL_SRC = "$PWD\..\..\src"; node test/cli.test.js
```

## Layout

```
extension.js       VS Code glue: diagnostics, Quick Fix provider, commands, status bar
lib/mapping.js     pure CLI-JSON -> diagnostic mapping (no 'vscode' import; unit-tested)
lib/cli.js         builds the python -m sqlguard command line and runs it
test/parse.test.js mapping tests against test/fixture.json
test/cli.test.js   runner tests against test/stub (contract stub, not the real detector)
```

## How a fix is applied

The `fix` object holds 1-based `start_line` and `end_line` and the full new
text for those lines. The Quick Fix replaces everything from column 0 of
`start_line` to the end of `end_line`. The line break after `end_line` stays
in place, and one trailing newline in `replacement` is dropped so the fix
does not add a blank line. Newlines are converted to the document's own line
ending (LF or CRLF).

When a file changes after its last scan, the line numbers in its fixes may
no longer match. In that case the lightbulb offers **re-scan** instead of
applying a fix that could land on the wrong line. With scan on save, saving
the file refreshes the findings.
