"""SQLGuard command-line interface.

  python -m sqlguard scan PATH... [--format text|json|sarif] [--ml tfidf|codebert|none] [--threshold T] [--all]
  python -m sqlguard fix FILE [--write]
  python -m sqlguard guard-check "SQL" [--model PATH]

Exit codes: 0 = no findings, 1 = findings, 2 = error.  stdout carries only the report.
"""
from __future__ import annotations

import argparse
import io
import json
import os
import sys


def _out(text: str) -> None:
    sys.stdout.buffer.write(text.encode("utf-8"))
    sys.stdout.buffer.write(b"\n")
    sys.stdout.flush()


def cmd_scan(a) -> int:
    from .engine import Engine, to_report
    from .sarif import to_sarif
    missing = [p for p in a.paths if not os.path.exists(p)]
    if missing:
        print("sqlguard: path not found: " + ", ".join(missing), file=sys.stderr)
        return 2
    eng = Engine(ml=a.ml, threshold=a.threshold, fixes=not a.no_fix)
    if a.ml != "none" and eng.scorer is None:
        print(f"sqlguard: ML model '{a.ml}' not available, falling back to static analysis only", file=sys.stderr)
    sites = eng.scan_paths(a.paths)
    for f, e in eng.errors:
        print(f"sqlguard: could not analyse {f}: {e}", file=sys.stderr)
    vuln = [s for s in sites if s.decision == "vulnerable"]
    if a.format == "json":
        _out(json.dumps(to_report(sites, include_safe=a.all, engine=eng), indent=2))
    elif a.format == "sarif":
        _out(json.dumps(to_sarif(sites, a.base), indent=2))
    else:
        shown = sites if a.all else vuln
        for s in shown:
            sev = "HIGH" if (s.hybrid_score or 0) >= 0.8 else ("MED " if (s.hybrid_score or 0) >= 0.6 else "LOW ")
            ml = f"{s.ml_score:.2f}" if s.ml_score is not None else " -- "
            _out(f"{s.file}:{s.line}:{s.col + 1}: [{sev}] {s.rule_id} hybrid={s.hybrid_score:.2f} "
                 f"static={s.static_score:.2f} ml={ml} {s.decision}\n    {s.message}")
            if s.fix is not None and not a.no_fix:
                _out("    fix: " + s.fix.explanation)
                for ln in s.fix.replacement.splitlines():
                    _out("      | " + ln)
        st = eng.stats
        _out(f"\n{len(vuln)} finding(s) in {st['files']} file(s), {st['lines']} lines, "
             f"{st['sinks']} SQL sink(s) analysed in {st['seconds']:.2f}s  [ml={eng.ml_kind}]")
    return 1 if vuln else 0


def cmd_fix(a) -> int:
    from .engine import Engine, LANG_BY_EXT
    path = a.file
    lang = LANG_BY_EXT.get(os.path.splitext(path)[1].lower())
    if lang is None:
        print("sqlguard: unsupported file type", file=sys.stderr)
        return 2
    with open(path, "rb") as fh:
        raw = fh.read()
    crlf = b"\r\n" in raw
    src = raw.decode("utf-8").replace("\r\n", "\n")
    eng = Engine(ml=a.ml, fixes=True)
    applied = 0
    if lang == "python":
        from .fixers.python_fixer import fix_source
        new, applied = fix_source(src, path)
    else:
        new = src
        for _ in range(20):
            sites = [s for s in eng.scan_source(new, lang, path) if s.decision == "vulnerable" and s.fix]
            if not sites:
                break
            fx = sites[0].fix
            lines = new.split("\n")
            cand = "\n".join(lines[:fx.start_line - 1] + fx.replacement.split("\n") + lines[fx.end_line:])
            if cand == new:
                break
            new = cand
            applied += 1
    remaining = [s for s in eng.scan_source(new, lang, path) if s.decision == "vulnerable"]
    if a.write:
        if applied:
            out = new.replace("\n", "\r\n") if crlf else new
            with open(path, "wb") as fh:
                fh.write(out.encode("utf-8"))
        print(f"sqlguard: applied {applied} fix(es); {len(remaining)} finding(s) remain", file=sys.stderr)
    else:
        _out(new)
        print(f"sqlguard: {applied} fix(es) available; {len(remaining)} finding(s) would remain", file=sys.stderr)
    return 1 if remaining else 0


def cmd_guard_check(a) -> int:
    from .runtime.guard import QueryGuard
    g = QueryGuard.load(a.model)
    verdict = g.inspect(a.sql)
    _out(json.dumps(verdict.__dict__, indent=2))
    return 1 if verdict.blocked else 0


def main(argv=None) -> int:
    if hasattr(sys.stderr, "reconfigure"):
        try:
            sys.stderr.reconfigure(encoding="utf-8")
        except Exception:
            pass
    ap = argparse.ArgumentParser(prog="sqlguard", description="Hybrid AI + static SQL injection detector and fixer")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("scan", help="scan files/directories")
    s.add_argument("paths", nargs="+")
    s.add_argument("--format", choices=["text", "json", "sarif"], default="text")
    s.add_argument("--ml", choices=["tfidf", "codebert", "none"], default="tfidf")
    s.add_argument("--threshold", type=float, default=None)
    s.add_argument("--all", action="store_true", help="also report sinks judged safe")
    s.add_argument("--no-fix", action="store_true")
    s.add_argument("--base", default=".", help="base directory for SARIF relative paths")
    f = sub.add_parser("fix", help="apply automatic fixes to a file")
    f.add_argument("file")
    f.add_argument("--write", action="store_true")
    f.add_argument("--ml", choices=["tfidf", "codebert", "none"], default="tfidf")
    g = sub.add_parser("guard-check", help="classify one SQL query with the runtime guard")
    g.add_argument("sql")
    g.add_argument("--model", default=None)
    a = ap.parse_args(argv)
    try:
        return {"scan": cmd_scan, "fix": cmd_fix, "guard-check": cmd_guard_check}[a.cmd](a)
    except KeyboardInterrupt:
        return 2
    except Exception as exc:
        print(f"sqlguard: error: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2
