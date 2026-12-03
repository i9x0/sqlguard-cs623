"""Hybrid detection engine: static front-ends + ML scorer + fusion + fix generation."""
from __future__ import annotations

import json
import os
import time
from typing import Iterable, List, Optional, Tuple

from .models import SinkSite, severity_of
from . import ml as mlmod

LANG_BY_EXT = {".py": "python", ".java": "java", ".js": "javascript", ".mjs": "javascript", ".cjs": "javascript"}
EXCLUDE_DIRS = {".git", ".hg", ".svn", ".venv", "venv", "env", "node_modules", "__pycache__", ".cache",
                "dist", "build", "site-packages", ".tox", ".mypy_cache", ".pytest_cache", "bower_components"}
HYBRID_CFG = os.path.join(mlmod.RESOURCE_DIR, "hybrid.json")
_DEFAULT_CFG = {"w_static": 0.5, "threshold": 0.5}


def load_cfg() -> dict:
    try:
        with open(HYBRID_CFG, encoding="utf-8") as fh:
            return {**_DEFAULT_CFG, **json.load(fh)}
    except OSError:
        return dict(_DEFAULT_CFG)


def fuse(static: float, ml: Optional[float], construction: str, w_static: float) -> float:
    """Hybrid score. Static certainty (constant / parameterized SQL) gates the ML opinion."""
    if construction in ("constant", "parameterized") or ml is None:
        return static
    return round(w_static * static + (1.0 - w_static) * ml, 4)


def analyze_source(source: str, language: str, filename: str = "<string>"):
    """Run the language front-end. Returns (sites, analyzer)."""
    if language == "python":
        from .analyzers.python_analyzer import PythonAnalyzer
        an = PythonAnalyzer(source, filename)
    elif language == "java":
        from .analyzers.java_analyzer import JavaAnalyzer
        an = JavaAnalyzer(source, filename)
    elif language == "javascript":
        from .analyzers.js_analyzer import JSAnalyzer
        an = JSAnalyzer(source, filename)
    else:
        raise ValueError(language)
    return an.analyze(), an


def attach_fix(site: SinkSite, source: str, analyzer) -> None:
    try:
        if site.language == "python":
            from .fixers.python_fixer import make_fix
            site.fix = make_fix(site, source, analyzer.paramstyle)
        elif site.language == "java":
            from .fixers.java_fixer import make_fix
            site.fix = make_fix(site, source)
        elif site.language == "javascript":
            site.fix = analyzer.make_fix(site)
    except Exception:
        site.fix = None


def iter_files(paths: Iterable[str]) -> Iterable[str]:
    for p in paths:
        if os.path.isfile(p):
            if os.path.splitext(p)[1].lower() in LANG_BY_EXT:
                yield os.path.abspath(p)
            continue
        for root, dirs, files in os.walk(p):
            dirs[:] = sorted(d for d in dirs if d not in EXCLUDE_DIRS and not d.startswith("."))
            for f in sorted(files):
                if os.path.splitext(f)[1].lower() in LANG_BY_EXT and not f.endswith(".min.js"):
                    yield os.path.abspath(os.path.join(root, f))


class Engine:
    def __init__(self, ml: str = "tfidf", ml_path: Optional[str] = None, threshold: Optional[float] = None,
                 w_static: Optional[float] = None, fixes: bool = True):
        cfg = load_cfg()
        self.threshold = cfg["threshold"] if threshold is None else threshold
        self.w_static = cfg["w_static"] if w_static is None else w_static
        self.scorer = None if ml == "none" else mlmod.get_scorer(ml, ml_path)
        self.ml_kind = ml if self.scorer is not None else "none"
        self.fixes = fixes
        self.errors: List[Tuple[str, str]] = []
        self.stats = {"files": 0, "lines": 0, "sinks": 0, "seconds": 0.0}

    def scan_source(self, source: str, language: str, filename: str = "<string>") -> List[SinkSite]:
        sites, an = analyze_source(source, language, filename)
        self._score(sites)
        if self.fixes:
            for s in sites:
                if s.decision == "vulnerable":
                    attach_fix(s, source, an)
        return sites

    def _score(self, sites: List[SinkSite]) -> None:
        dyn = [s for s in sites if s.dynamic]
        if self.scorer is not None and dyn:
            scores = self.scorer.score([s.slice_code for s in dyn])
            for s, sc in zip(dyn, scores):
                s.ml_score = round(float(sc), 4)
        for s in sites:
            s.hybrid_score = fuse(s.static_score, s.ml_score, s.construction, self.w_static)
            s.decision = "vulnerable" if s.hybrid_score >= self.threshold else "safe"

    def scan_paths(self, paths: Iterable[str]) -> List[SinkSite]:
        t0 = time.perf_counter()
        out: List[SinkSite] = []
        for f in iter_files(paths):
            lang = LANG_BY_EXT[os.path.splitext(f)[1].lower()]
            try:
                with open(f, encoding="utf-8", errors="replace") as fh:
                    src = fh.read()
                self.stats["files"] += 1
                self.stats["lines"] += src.count("\n") + 1
                sites = self.scan_source(src, lang, f)
                self.stats["sinks"] += len(sites)
                out += sites
            except Exception as exc:  # unparsable file etc.
                self.errors.append((f, f"{type(exc).__name__}: {str(exc)[:200]}"))
        self.stats["seconds"] = round(time.perf_counter() - t0, 3)
        return out


def to_report(sites: List[SinkSite], include_safe: bool = False, engine: Optional[Engine] = None) -> dict:
    from . import __version__
    findings = []
    for s in sites:
        if not include_safe and s.decision != "vulnerable":
            continue
        d = s.to_json()
        d["severity"] = severity_of(s.hybrid_score if s.hybrid_score is not None else s.static_score)
        for k in [k for k in d if k.startswith("_")]:
            d.pop(k)
        findings.append(d)
    rep = {"tool": "sqlguard", "version": __version__, "findings": findings}
    if engine is not None:
        rep["stats"] = dict(engine.stats, ml=engine.ml_kind, threshold=engine.threshold, w_static=engine.w_static)
        rep["errors"] = [{"file": f, "error": e} for f, e in engine.errors]
    return rep
