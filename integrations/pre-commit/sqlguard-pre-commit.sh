#!/usr/bin/env bash
# SQLGuard pre-commit gate (bash; Linux, macOS, Git Bash on Windows).
#
# Scans only the STAGED .py/.java/.js/.ts files and blocks the commit when
# SQLGuard reports findings. It scans the staged (index) version of each file,
# not the working-tree copy, so the check covers exactly what will be committed.
#
# Usage
#   As a plain git hook:   cp sqlguard-pre-commit.sh .git/hooks/pre-commit && chmod +x .git/hooks/pre-commit
#   Via pre-commit.com:    see .pre-commit-hooks.yaml (file names are passed as arguments)
#   By hand:               bash integrations/pre-commit/sqlguard-pre-commit.sh [files...]
#
# Environment
#   SQLGUARD_PYTHON        interpreter (default: <repo>/.venv, then python3/python on PATH)
#   SQLGUARD_SRC           folder containing the sqlguard package (default: <repo>/src if it exists)
#   SQLGUARD_THRESHOLD     only block on findings with hybrid_score >= this (default 0 = any finding)
#   SQLGUARD_MIN_SEVERITY  low|medium|high: lowest severity that blocks (default low)
#   SQLGUARD_FAIL_OPEN=1   allow the commit if SQLGuard itself errors (default: block)
#   SQLGUARD_SKIP=1        skip the check entirely (or use: git commit --no-verify)
#
# Exit codes: 0 = commit allowed, 1 = blocked (findings or scanner error).

set -u

say() { printf '%s\n' "SQLGuard: $*" >&2; }

if [ "${SQLGUARD_SKIP:-0}" = "1" ]; then
  say "skipped (SQLGUARD_SKIP=1)."
  exit 0
fi

repo_root=$(git rev-parse --show-toplevel 2>/dev/null) || { say "not inside a git repository."; exit 1; }
cd "$repo_root" || exit 1

# ---- paths for native (Windows) programs ------------------------------------
if command -v cygpath >/dev/null 2>&1; then
  to_win()   { cygpath -w "$1"; }   # C:\x\y  for python
  to_mixed() { cygpath -m "$1"; }   # C:/x/y  for git
else
  to_win()   { printf '%s' "$1"; }
  to_mixed() { printf '%s' "$1"; }
fi

# ---- pick the interpreter ---------------------------------------------------
find_python() {
  if [ -n "${SQLGUARD_PYTHON:-}" ]; then printf '%s' "$SQLGUARD_PYTHON"; return 0; fi
  local c
  for c in "$repo_root/.venv/Scripts/python.exe" "$repo_root/.venv/bin/python" \
           "$repo_root/venv/Scripts/python.exe" "$repo_root/venv/bin/python"; do
    if [ -x "$c" ]; then printf '%s' "$c"; return 0; fi
  done
  for c in python3 python; do
    # The Windows Store "python3" alias exists but fails, so actually run it.
    if command -v "$c" >/dev/null 2>&1 && "$c" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)' >/dev/null 2>&1; then
      printf '%s' "$c"; return 0
    fi
  done
  return 1
}

# ---- collect candidate files ------------------------------------------------
files=()
if [ "$#" -gt 0 ]; then
  files=("$@")
else
  while IFS= read -r -d '' f; do files+=("$f"); done \
    < <(git -c core.quotepath=off diff --cached --name-only --diff-filter=ACMR -z)
fi

selected=()
for f in ${files[@]+"${files[@]}"}; do
  case "$f" in
    *.py|*.java|*.js|*.ts) selected+=("$f") ;;
  esac
done

if [ "${#selected[@]}" -eq 0 ]; then
  say "no staged .py/.java/.js/.ts files; nothing to scan."
  exit 0
fi

PY=$(find_python) || { say "no usable Python found. Set SQLGUARD_PYTHON."; [ "${SQLGUARD_FAIL_OPEN:-0}" = "1" ] && exit 0; exit 1; }

src="${SQLGUARD_SRC:-}"
if [ -z "$src" ] && [ -d "$repo_root/src/sqlguard" ]; then src="$repo_root/src"; fi
if [ -n "$src" ]; then
  sep=$("$PY" -c 'import os; print(os.pathsep)' 2>/dev/null | tr -d '\r')
  src_native=$(to_win "$src")
  export PYTHONPATH="$src_native${PYTHONPATH:+${sep:-:}$PYTHONPATH}"
fi
export PYTHONIOENCODING=utf-8 PYTHONUTF8=1

# ---- export the staged versions into a temp tree ----------------------------
work=$(mktemp -d 2>/dev/null || mktemp -d -t sqlguard)
trap 'rm -rf "$work"' EXIT
stage="$work/staged"
mkdir -p "$stage"

printf '%s\0' "${selected[@]}" | git checkout-index --prefix="$(to_mixed "$stage")/" -z --stdin 2>/dev/null
for f in "${selected[@]}"; do
  if [ ! -f "$stage/$f" ] && [ -f "$f" ]; then
    # Not in the index (e.g. `pre-commit run --files` on an untracked file): use the working copy.
    mkdir -p "$stage/$(dirname "$f")" && cp "$f" "$stage/$f"
  fi
done

say "scanning ${#selected[@]} staged file(s) with $PY ..."

out="$work/report.json"
err="$work/stderr.txt"
"$PY" -m sqlguard scan "$(to_win "$stage")" --format json >"$out" 2>"$err"
rc=$?

if [ "$rc" -ne 0 ] && [ "$rc" -ne 1 ]; then
  say "scanner error (exit $rc). Last lines of stderr:"
  tail -n 15 "$err" >&2
  if [ "${SQLGUARD_FAIL_OPEN:-0}" = "1" ]; then say "SQLGUARD_FAIL_OPEN=1, allowing commit."; exit 0; fi
  say "commit blocked. Fix the scanner setup, or set SQLGUARD_FAIL_OPEN=1 / use --no-verify."
  exit 1
fi

# ---- report and decide ------------------------------------------------------
REPORT_PY=$(cat <<'PYEOF'
import json, os, sys
out, root = sys.argv[1], sys.argv[2]
threshold = float(sys.argv[3] or 0)
min_sev = (sys.argv[4] or "low").lower()
rank = {"info": 0, "low": 1, "medium": 2, "high": 3, "critical": 4}
with open(out, encoding="utf-8-sig") as fh:
    text = fh.read()
try:
    data = json.loads(text)
except ValueError:
    s, e = text.find("{"), text.rfind("}")
    if s < 0 or e <= s:
        print("SQLGuard: scanner output is not JSON", file=sys.stderr)
        sys.exit(3)
    data = json.loads(text[s:e + 1])
if not isinstance(data, dict) or not isinstance(data.get("findings"), list):
    print("SQLGuard: scanner JSON has no findings array", file=sys.stderr)
    sys.exit(3)
root_n = os.path.normcase(os.path.abspath(root))
blocking = []
for f in data.get("findings") or []:
    sev = str(f.get("severity", "")).lower()
    if rank.get(sev, 2) < rank.get(min_sev, 1):
        continue
    h = f.get("hybrid_score")
    if isinstance(h, (int, float)) and h < threshold:
        continue
    p = os.path.abspath(str(f.get("file", "")))
    if os.path.normcase(p).startswith(root_n + os.sep):
        p = os.path.relpath(p, root)
    blocking.append((p.replace(os.sep, "/"), f))

def score(v):
    return "%.2f" % v if isinstance(v, (int, float)) else "n/a"

if not blocking:
    print("SQLGuard: no blocking findings in staged files.", file=sys.stderr)
    sys.exit(0)
print("", file=sys.stderr)
print("SQLGuard: %d possible SQL injection(s) in staged files:" % len(blocking), file=sys.stderr)
fixable = set()
for p, f in sorted(blocking, key=lambda x: (x[0], x[1].get("line") or 0)):
    col = (f.get("col") or 0) + 1
    print("  %s:%s:%s  [%s] %s  %s" % (p, f.get("line"), col, str(f.get("severity", "?")).upper(),
          f.get("rule_id", "?"), f.get("message", "")), file=sys.stderr)
    print("      hybrid=%s static=%s ml=%s decision=%s" % (score(f.get("hybrid_score")),
          score(f.get("static_score")), score(f.get("ml_score")), f.get("decision", "?")), file=sys.stderr)
    fix = f.get("fix")
    if isinstance(fix, dict):
        print("      fix available: %s" % fix.get("explanation", ""), file=sys.stderr)
        fixable.add(p)
print("", file=sys.stderr)
for p in sorted(fixable):
    q = '"%s"' % p if " " in p else p
    print("  auto-fix: python -m sqlguard fix %s --write   (then re-stage the file)" % q, file=sys.stderr)
print("Commit blocked. Fix the findings, or bypass with: git commit --no-verify", file=sys.stderr)
sys.exit(1)
PYEOF
)

"$PY" -c "$REPORT_PY" "$(to_win "$out")" "$(to_win "$stage")" "${SQLGUARD_THRESHOLD:-0}" "${SQLGUARD_MIN_SEVERITY:-low}"
verdict=$?

case "$verdict" in
  0) exit 0 ;;
  1) exit 1 ;;
  *)
    say "could not read the scanner output (stderr follows)."
    tail -n 15 "$err" >&2
    [ "${SQLGUARD_FAIL_OPEN:-0}" = "1" ] && exit 0
    exit 1 ;;
esac
