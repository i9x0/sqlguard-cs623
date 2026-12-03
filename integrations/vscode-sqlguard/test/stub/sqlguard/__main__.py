"""Contract stub of the SQLGuard CLI, used ONLY by the integration tests.

It is not the real detector. It flags any line containing the marker
``SQLGUARD_STUB_VULN`` and "fixes" it by replacing the marker with
``SQLGUARD_STUB_SAFE``. It follows the same CLI contract as the real core:

  python -m sqlguard scan <path> --format json|sarif   exit 0 / 1 / 2
  python -m sqlguard fix <file> --write
"""
import json
import os
import sys

MARK = "SQLGUARD_STUB_VULN"
SAFE = "SQLGUARD_STUB_SAFE"
EXTS = (".py", ".java", ".js", ".mjs", ".cjs")
SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__"}


def iter_files(target):
    if os.path.isfile(target):
        yield os.path.abspath(target)
        return
    for root, dirs, files in os.walk(target):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            if name.endswith(EXTS):
                yield os.path.abspath(os.path.join(root, name))


def scan(target):
    findings = []
    for path in iter_files(target):
        with open(path, encoding="utf-8") as fh:
            lines = fh.read().splitlines()
        for i, text in enumerate(lines, start=1):
            col = text.find(MARK)
            if col < 0:
                continue
            high = "HIGH" in text
            findings.append({
                "file": path, "line": i, "col": col, "end_line": i,
                "end_col": col + len(MARK), "language": "python",
                "rule_id": "SQLI-STUB", "severity": "high" if high else "medium",
                "message": "stub finding", "static_score": 0.9, "ml_score": 0.8,
                "hybrid_score": 0.85, "decision": "vulnerable",
                "fix": {"start_line": i, "end_line": i,
                        "replacement": text.replace(MARK, SAFE) + "\n",
                        "explanation": "stub fix"},
            })
    return findings


def to_sarif(findings):
    level = {"high": "error", "medium": "warning", "low": "note"}
    return {
        "version": "2.1.0",
        "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
        "runs": [{
            "tool": {"driver": {"name": "sqlguard", "version": "1.0.0",
                                "rules": [{"id": "SQLI-STUB"}]}},
            "results": [{
                "ruleId": f["rule_id"], "level": level[f["severity"]],
                "message": {"text": f["message"]},
                "properties": {"severity": f["severity"], "hybrid_score": f["hybrid_score"]},
                "locations": [{"physicalLocation": {
                    "artifactLocation": {"uri": f["file"].replace("\\", "/")},
                    "region": {"startLine": f["line"], "startColumn": f["col"] + 1}}}],
            } for f in findings],
        }],
    }


def main(argv):
    if len(argv) < 2 or argv[0] not in ("scan", "fix"):
        print("usage: sqlguard scan <path> [--format json|sarif] | fix <file> --write", file=sys.stderr)
        return 2
    cmd, target = argv[0], argv[1]
    if not os.path.exists(target):
        print("error: path not found: %s" % target, file=sys.stderr)
        return 2
    if cmd == "scan":
        fmt = argv[argv.index("--format") + 1] if "--format" in argv else "json"
        findings = scan(target)
        print("stub: scanned %s" % target, file=sys.stderr)  # diagnostics go to stderr only
        if fmt == "sarif":
            json.dump(to_sarif(findings), sys.stdout)
        else:
            json.dump({"tool": "sqlguard", "version": "1.0.0", "findings": findings}, sys.stdout)
        sys.stdout.write("\n")
        return 1 if findings else 0
    # fix
    with open(target, encoding="utf-8", newline="") as fh:
        text = fh.read()
    count = text.count(MARK)
    if "--write" in argv and count:
        with open(target, "w", encoding="utf-8", newline="") as fh:
            fh.write(text.replace(MARK, SAFE))
    print("fixed %d issue(s) in %s" % (count, target))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
