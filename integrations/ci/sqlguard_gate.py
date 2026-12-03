#!/usr/bin/env python3
"""SQLGuard CI gate. Uses only the standard library.

Reads the JSON report from ``python -m sqlguard scan <path> --format json``
and decides whether the pipeline passes. It can also emit GitHub
annotations, a GitHub job summary, and a GitLab Code Quality report.

    python integrations/ci/sqlguard_gate.py sqlguard.json --fail-on high [--threshold 0.5]
           [--github] [--codequality gl-code-quality-report.json] [--root .]

Exit codes: 0 = gate passed, 1 = gate failed (blocking findings),
2 = the report is missing or unreadable (treated as a failure by CI).
"""
import argparse
import hashlib
import json
import os
import sys

RANK = {"info": 0, "low": 1, "medium": 2, "high": 3, "critical": 4}
CODEQUALITY_SEVERITY = {"info": "info", "low": "minor", "medium": "major", "high": "critical", "critical": "blocker"}
GITHUB_LEVEL = {"info": "notice", "low": "notice", "medium": "warning", "high": "error", "critical": "error"}


def load_report(path):
    with open(path, encoding="utf-8-sig") as fh:
        text = fh.read()
    try:
        data = json.loads(text)
    except ValueError:
        start, end = text.find("{"), text.rfind("}")
        if start < 0 or end <= start:
            raise ValueError("report is not JSON")
        data = json.loads(text[start:end + 1])
    if not isinstance(data, dict) or not isinstance(data.get("findings"), list):
        raise ValueError('report has no "findings" array')
    return data


def rel_path(path, root):
    path = os.path.abspath(str(path or ""))
    root = os.path.abspath(root)
    try:
        rel = os.path.relpath(path, root)
    except ValueError:  # different drive on Windows
        return path.replace(os.sep, "/")
    if rel.startswith(".."):
        return path.replace(os.sep, "/")
    return rel.replace(os.sep, "/")


def fmt(v):
    return "%.2f" % v if isinstance(v, (int, float)) and not isinstance(v, bool) else "n/a"


def gh_escape(s, prop=False):
    s = str(s).replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
    if prop:
        s = s.replace(":", "%3A").replace(",", "%2C")
    return s


def main(argv=None):
    ap = argparse.ArgumentParser(description="SQLGuard CI gate")
    ap.add_argument("report", help="JSON report from `sqlguard scan --format json`")
    ap.add_argument("--fail-on", default="high", choices=["critical", "high", "medium", "low", "none"],
                    help="lowest severity that fails the build (default: high)")
    ap.add_argument("--threshold", type=float, default=0.0,
                    help="ignore findings whose hybrid_score is below this (default 0)")
    ap.add_argument("--root", default=".", help="repository root for relative paths")
    ap.add_argument("--github", action="store_true", help="emit GitHub annotations and job summary")
    ap.add_argument("--codequality", metavar="FILE", help="write a GitLab Code Quality report")
    args = ap.parse_args(argv)

    try:
        report = load_report(args.report)
    except (OSError, ValueError) as exc:
        print("sqlguard-gate: cannot read %s: %s" % (args.report, exc), file=sys.stderr)
        return 2

    findings = []
    for f in report["findings"]:
        if not isinstance(f, dict):
            continue
        h = f.get("hybrid_score")
        if isinstance(h, (int, float)) and h < args.threshold:
            continue
        f = dict(f)
        f["_sev"] = str(f.get("severity", "medium")).lower()
        f["_path"] = rel_path(f.get("file"), args.root)
        findings.append(f)
    findings.sort(key=lambda f: (-RANK.get(f["_sev"], 2), f["_path"], f.get("line") or 0))

    fail_rank = 99 if args.fail_on == "none" else RANK[args.fail_on]
    blocking = [f for f in findings if RANK.get(f["_sev"], 2) >= fail_rank]
    blocking_ids = set(id(f) for f in blocking)

    counts = {}
    for f in findings:
        counts[f["_sev"]] = counts.get(f["_sev"], 0) + 1
    summary = ", ".join("%d %s" % (counts[k], k) for k in sorted(counts, key=lambda k: -RANK.get(k, 2))) or "none"

    for f in findings:
        mark = "BLOCK" if id(f) in blocking_ids else "warn "
        print("%s %s:%s:%s [%s] %s  %s  (hybrid=%s static=%s ml=%s)" % (
            mark, f["_path"], f.get("line"), (f.get("col") or 0) + 1, f["_sev"].upper(),
            f.get("rule_id", "?"), f.get("message", ""), fmt(f.get("hybrid_score")),
            fmt(f.get("static_score")), fmt(f.get("ml_score"))))
    print("sqlguard-gate: findings: %s; blocking (>= %s): %d" % (summary, args.fail_on, len(blocking)))

    if args.github:
        for f in findings:
            level = GITHUB_LEVEL.get(f["_sev"], "warning")
            print("::%s file=%s,line=%s,col=%s,title=%s::%s" % (
                level, gh_escape(f["_path"], True), f.get("line") or 1, (f.get("col") or 0) + 1,
                gh_escape("SQLGuard " + str(f.get("rule_id", "")), True),
                gh_escape("%s (hybrid %s)" % (f.get("message", ""), fmt(f.get("hybrid_score"))))))
        summary_file = os.environ.get("GITHUB_STEP_SUMMARY")
        if summary_file:
            with open(summary_file, "a", encoding="utf-8") as fh:
                fh.write("## SQLGuard\n\n")
                fh.write("**%s** - findings: %s; blocking (severity >= %s): %d\n\n" % (
                    "FAILED" if blocking else "PASSED", summary, args.fail_on, len(blocking)))
                if findings:
                    fh.write("| Severity | Location | Rule | Hybrid | Static | ML | Fix |\n|---|---|---|---|---|---|---|\n")
                    for f in findings[:200]:
                        fh.write("| %s | `%s:%s` | %s | %s | %s | %s | %s |\n" % (
                            f["_sev"], f["_path"], f.get("line"), f.get("rule_id", ""),
                            fmt(f.get("hybrid_score")), fmt(f.get("static_score")), fmt(f.get("ml_score")),
                            "yes" if isinstance(f.get("fix"), dict) else "no"))

    if args.codequality:
        issues = []
        for f in findings:
            fp = hashlib.sha256(("%s|%s|%s|%s" % (f.get("rule_id"), f["_path"], f.get("line"), f.get("message"))).encode("utf-8")).hexdigest()
            issues.append({
                "type": "issue",
                "check_name": str(f.get("rule_id", "SQLGUARD")),
                "description": "%s (hybrid %s, static %s, ml %s)" % (
                    f.get("message", "Possible SQL injection"), fmt(f.get("hybrid_score")),
                    fmt(f.get("static_score")), fmt(f.get("ml_score"))),
                "categories": ["Security"],
                "severity": CODEQUALITY_SEVERITY.get(f["_sev"], "major"),
                "fingerprint": fp,
                "location": {"path": f["_path"], "lines": {"begin": int(f.get("line") or 1),
                                                           "end": int(f.get("end_line") or f.get("line") or 1)}},
            })
        with open(args.codequality, "w", encoding="utf-8") as fh:
            json.dump(issues, fh, indent=2)

    return 1 if blocking else 0


if __name__ == "__main__":
    sys.exit(main())
