"""SARIF 2.1.0 export (GitHub code scanning / GitLab / IDEs)."""
from __future__ import annotations

import os
from typing import List

from .models import SinkSite, severity_of

LEVEL = {"high": "error", "medium": "warning", "low": "note"}


def to_sarif(sites: List[SinkSite], base: str = ".") -> dict:
    from . import __version__
    base = os.path.abspath(base)
    rules, results = {}, []
    for s in sites:
        if s.decision != "vulnerable":
            continue
        sev = severity_of(s.hybrid_score if s.hybrid_score is not None else s.static_score)
        rules.setdefault(s.rule_id, {
            "id": s.rule_id,
            "name": s.rule_id.replace("-", ""),
            "shortDescription": {"text": "Possible SQL injection (CWE-89)"},
            "fullDescription": {"text": "SQL text built from untrusted data is passed to a database API."},
            "helpUri": "https://cwe.mitre.org/data/definitions/89.html",
            "properties": {"tags": ["security", "external/cwe/cwe-89"], "security-severity": "8.8"},
        })
        try:
            rel = os.path.relpath(os.path.abspath(s.file), base).replace(os.sep, "/")
        except ValueError:
            rel = s.file.replace(os.sep, "/")
        res = {
            "ruleId": s.rule_id,
            "level": LEVEL[sev],
            "message": {"text": s.message},
            "locations": [{"physicalLocation": {
                "artifactLocation": {"uri": rel, "uriBaseId": "%SRCROOT%"},
                "region": {"startLine": s.line, "startColumn": s.col + 1, "endLine": s.end_line}}}],
            "properties": {"static_score": s.static_score, "ml_score": s.ml_score,
                           "hybrid_score": s.hybrid_score, "construction": s.construction},
        }
        if s.fix is not None:
            res["fixes"] = [{"description": {"text": s.fix.explanation}, "artifactChanges": [{
                "artifactLocation": {"uri": rel, "uriBaseId": "%SRCROOT%"},
                "replacements": [{"deletedRegion": {"startLine": s.fix.start_line, "endLine": s.fix.end_line},
                                  "insertedContent": {"text": s.fix.replacement + "\n"}}]}]}]
        results.append(res)
    return {
        "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
        "version": "2.1.0",
        "runs": [{"tool": {"driver": {"name": "SQLGuard", "version": __version__,
                                      "informationUri": "https://owasp.org/Top10/",
                                      "rules": list(rules.values())}},
                  "originalUriBaseIds": {"%SRCROOT%": {"uri": "file:///" + base.replace(os.sep, "/").lstrip("/") + "/"}},
                  "results": results}],
    }
