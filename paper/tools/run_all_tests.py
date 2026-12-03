"""Run every test suite and write docs/TEST_RESULTS.md with the real output.

Run from the repository root:  python paper/tools/run_all_tests.py
"""
import datetime
import os
import platform
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PY = os.path.join(ROOT, ".venv", "Scripts", "python.exe")
EXT = os.path.join(ROOT, "integrations", "vscode-sqlguard")


def run(cmd, cwd, env_extra=None):
    env = dict(os.environ, **(env_extra or {}))
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                       env=env, shell=isinstance(cmd, str))
    out = (p.stdout + p.stderr).replace(ROOT, "<repo>").replace(ROOT.replace("\\", "/"), "<repo>")
    return p.returncode, out.strip()


sections = []
rc1, out1 = run([PY, "-m", "unittest", "discover", "-s", "tests", "-v"], ROOT)
sections.append(("Core unit tests", "python -m unittest discover -s tests -v", "repository root", rc1, out1))
rc2, out2 = run("npm test", EXT)
sections.append(("VS Code extension (contract stub)", "npm test", "integrations/vscode-sqlguard", rc2, out2))
rc3, out3 = run("npm test", EXT, {"SQLGUARD_TEST_PYTHON": PY, "SQLGUARD_TEST_REAL_SRC": os.path.join(ROOT, "src")})
sections.append(("VS Code extension against the real core", "npm test  (with SQLGUARD_TEST_PYTHON and SQLGUARD_TEST_REAL_SRC set)",
                 "integrations/vscode-sqlguard", rc3, out3))
rc4, out4 = run([PY, "-m", "sqlguard", "scan", os.path.join("tests", "samples")], ROOT, {"PYTHONPATH": "src"})
sections.append(("Smoke test of the command-line tool", "python -m sqlguard scan tests/samples   (PYTHONPATH=src)",
                 "repository root", rc4, out4))

rc5, out5 = run([sys.executable, os.path.join("paper", "tools", "check_deliverables.py")], ROOT)
out5 = "\n".join(l for l in out5.splitlines() if "fitz" not in l)
sections.append(("Consistency of the paper (PDF), Word copy and slides", "python paper/tools/check_deliverables.py",
                 "repository root", rc5, out5))

node = subprocess.run("node --version", shell=True, capture_output=True, text=True).stdout.strip()
lines = ["# Test results", "",
         f"Run on {datetime.date.today().isoformat()} on {platform.system()} {platform.release()}, "
         f"Python {platform.python_version()}, Node {node}.", "",
         "| Suite | Command | Exit code |", "|---|---|---|"]
for name, cmd, _, rc, _ in sections:
    lines.append(f"| {name} | `{cmd}` | {rc} |")
lines += ["", "Exit code 0 means every test passed. For the smoke test, exit code 1 is the expected result: "
          "it means findings were reported (the sample file is deliberately vulnerable).", ""]
for name, cmd, cwd, rc, out in sections:
    lines += [f"## {name}", "", f"Command (from `{cwd}`): `{cmd}`", "", "```text", out, "```", ""]
open(os.path.join(ROOT, "docs", "TEST_RESULTS.md"), "w", encoding="utf-8", newline="\n").write("\n".join(lines))
for name, cmd, _, rc, out in sections:
    print(f"{name}: exit {rc}; last line: {out.splitlines()[-1] if out else ''}")
