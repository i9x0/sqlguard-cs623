"""Shared data structures for SQLGuard."""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from typing import List, Optional

# How the SQL string handed to the sink was built.
CONSTRUCTIONS = (
    "constant",       # literal string only
    "parameterized",  # literal with placeholders + separate parameters
    "concat",         # "..." + x
    "fstring",        # f"...{x}..."  (Python)
    "format",         # "...{}".format(x) / String.format
    "percent",        # "...%s" % x  (Python string formatting, NOT driver params)
    "template",       # `...${x}...`  (JavaScript template literal)
    "builder",        # StringBuilder / list.join / += accumulation
    "unknown",        # could not resolve (call result, attribute, ...)
)

# Taint strength of the data that reaches the SQL string.
TAINT_NONE = 0          # constants only
TAINT_SANITIZED = 1     # tainted but passed through a type cast / sanitizer
TAINT_UNKNOWN = 2       # non-constant value of unknown origin
TAINT_PARAM = 3         # function parameter (caller may pass user data)
TAINT_SOURCE = 4        # direct user-input source (HTTP request, input(), argv ...)

TAINT_NAMES = {0: "none", 1: "sanitized", 2: "unknown", 3: "param", 4: "source"}


@dataclass
class Fix:
    start_line: int
    end_line: int
    replacement: str
    explanation: str
    kind: str = "parameterize"   # parameterize | allowlist | prepared_statement


@dataclass
class SinkSite:
    """One place where SQL text is handed to a database API."""
    file: str
    language: str
    line: int
    col: int
    end_line: int
    end_col: int
    sink: str
    sql_expr: str
    construction: str
    taint: int
    taint_sources: List[str] = field(default_factory=list)
    escaped: bool = False            # quote-escaping detected (insufficient defence)
    identifier_context: bool = False  # value interpolated where an identifier is expected
    has_params: bool = False
    slice_code: str = ""             # backward slice used by the ML model
    static_score: float = 0.0
    rule_id: str = ""
    message: str = ""
    fix: Optional[Fix] = None
    # filled by the hybrid engine
    ml_score: Optional[float] = None
    hybrid_score: Optional[float] = None
    decision: str = ""

    @property
    def dynamic(self) -> bool:
        return self.construction not in ("constant", "parameterized")

    def to_json(self) -> dict:
        d = asdict(self)
        d["taint"] = TAINT_NAMES.get(self.taint, str(self.taint))
        d["severity"] = severity_of(self.hybrid_score if self.hybrid_score is not None else self.static_score)
        return d


def severity_of(score: float) -> str:
    if score >= 0.8:
        return "high"
    if score >= 0.6:
        return "medium"
    return "low"


def static_score_for(construction: str, taint: int, identifier_context: bool, escaped: bool) -> float:
    """Rule-based risk score of the static analyzer (0..1)."""
    if construction in ("constant", "parameterized"):
        return 0.02
    if construction == "unknown":
        # we could not see how the string was built
        return {TAINT_NONE: 0.05, TAINT_SANITIZED: 0.1, TAINT_UNKNOWN: 0.35,
                TAINT_PARAM: 0.55, TAINT_SOURCE: 0.75}[taint]
    base = {TAINT_NONE: 0.08, TAINT_SANITIZED: 0.22, TAINT_UNKNOWN: 0.5,
            TAINT_PARAM: 0.82, TAINT_SOURCE: 0.95}[taint]
    if escaped and taint >= TAINT_PARAM:
        base = max(base - 0.05, 0.7)   # escaping is not a reliable defence
    if identifier_context and taint >= TAINT_PARAM:
        base = max(base, 0.88)
    return round(base, 3)


def rule_id_for(language: str, construction: str, identifier_context: bool) -> str:
    lang = {"python": "PY", "java": "JAVA", "javascript": "JS"}.get(language, language.upper())
    if identifier_context:
        return f"SQLI-{lang}-IDENTIFIER"
    return f"SQLI-{lang}-{construction.upper()}"


def message_for(site: "SinkSite") -> str:
    how = {
        "concat": "string concatenation",
        "fstring": "an f-string",
        "format": "string formatting (.format / String.format)",
        "percent": "Python %-formatting (not driver parameters)",
        "template": "a template literal",
        "builder": "incremental string building",
        "unknown": "a value whose construction could not be resolved",
    }.get(site.construction, site.construction)
    who = {
        TAINT_SOURCE: f"user-controlled input ({', '.join(site.taint_sources[:3]) or 'request data'})",
        TAINT_PARAM: f"function parameter(s) ({', '.join(site.taint_sources[:3])})",
        TAINT_UNKNOWN: "non-constant data of unknown origin",
        TAINT_SANITIZED: "type-cast/sanitized data",
        TAINT_NONE: "constant data",
    }[site.taint]
    msg = f"SQL query passed to {site.sink}() is built with {how} from {who}."
    if site.escaped:
        msg += " Manual quote escaping was detected; escaping is bypassable and not a substitute for parameters."
    if site.identifier_context:
        msg += " The value is used as an SQL identifier/keyword, which cannot be parameterized: use an allow-list."
    else:
        msg += " Use a parameterized query."
    return msg
