"""Runtime protection layer: intercepts SQL before it reaches the database.

Three checks, cheapest first:
  1. Structural allow-list: the query skeleton (literals -> ?) must match a
     skeleton learned from legitimate traffic (learning mode).  Injected SQL
     changes the skeleton, parameterized SQL never does.
  2. Lexical heuristics: tautologies, stacked statements, UNION SELECT, comment
     truncation after a quote, time-delay functions, catalog probing, quote
     imbalance.
  3. ML classifier: character n-gram TF-IDF + logistic regression trained on
     benign vs. injected queries.

`GuardedConnection` wraps any DB-API 2.0 connection (sqlite3, psycopg2, pymysql ...).
"""
from __future__ import annotations

import json
import os
import re
import threading
import time
from dataclasses import dataclass, field
from typing import Dict, List, Optional

RES = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "resources")
DEFAULT_MODEL = os.path.join(RES, "query_guard.joblib")

_STR = re.compile(r"'(?:[^']|'')*'|\"(?:[^\"]|\"\")*\"")
_NUM = re.compile(r"\b0x[0-9a-f]+\b|\b\d+(?:\.\d+)?\b", re.I)
_WS = re.compile(r"\s+")
_LIST = re.compile(r"\(\s*\?(?:\s*,\s*\?)+\s*\)")
_PH = re.compile(r"%s|\$\d+|:\w+|\?")

# Heuristics are evaluated on the *masked* query (string and numeric literals -> '?'),
# so that benign data such as 'tea; coffee' or 'union jack' inside a literal never fires them.
HEURISTICS = [
    ("tautology", re.compile(r"(?:\bor|\|\|)\s+\(?\s*(?:\?\s*(?:=|<>|!=|>=|<=|>|<|\blike\b)\s*\?|true\b|not\s+false\b|\?\s*$)", re.I), 0.9),
    ("union_select", re.compile(r"\bunion\b(?:\s+all)?\s*(?:\/\*.*?\*\/\s*)*select\b", re.I | re.S), 0.95),
    ("stacked_query", re.compile(r";\s*(?:drop|delete|insert|update|create|alter|truncate|exec|execute|shutdown|grant|copy|select)\b", re.I), 0.95),
    ("comment_truncation", re.compile(r"--|#|\/\*"), 0.85),
    ("time_delay", re.compile(r"\b(?:sleep|pg_sleep|benchmark|waitfor\s+delay|dbms_lock\.sleep|randomblob)\b", re.I), 0.95),
    ("catalog_probe", re.compile(r"\b(?:information_schema|pg_catalog|sqlite_master|mysql\.user|sys\.objects|pg_shadow|xp_cmdshell)\b", re.I), 0.85),
    ("error_based", re.compile(r"\b(?:extractvalue|updatexml)\s*\(|\bcast\s*\(.+\bas\s+int|\bconvert\s*\(\s*int|\bexp\s*\(\s*~", re.I), 0.85),
    ("inline_comment_obfuscation", re.compile(r"\/\*.*?\*\/", re.S), 0.85),
    ("char_encoding", re.compile(r"\b(?:char|chr|nchar)\s*\(\s*\?|\bconcat\s*\(", re.I), 0.75),
    ("boolean_probe", re.compile(r"\b(?:and|or)\s+\?\s*(?:=|>|<)\s*\?|\b(?:and|or)\s+\(?\s*select\b|\b(?:and|or)\s+(?:ascii|substr|substring|length)\s*\(", re.I), 0.8),
]


def mask_literals(sql: str) -> str:
    s = _STR.sub("?", sql)
    return _NUM.sub("?", s)


def ml_view(sql: str) -> str:
    """What the ML classifier sees: the query structure outside literals, lower-cased.
    A real injection must break out of its literal, so it is always visible here, while
    benign data (even 'tea; coffee -- union select') is not."""
    return mask_literals(sql).lower()


def skeleton(sql: str) -> str:
    """Normalise a query to its structure: literals and placeholders become '?'."""
    s = _STR.sub("?", sql)
    s = _NUM.sub("?", s)
    s = _PH.sub("?", s)
    s = _WS.sub(" ", s).strip().lower().rstrip(";").strip()
    s = _LIST.sub("(?)", s)
    return s


def quote_imbalance(sql: str) -> bool:
    stripped = sql.replace("''", "")
    return stripped.count("'") % 2 == 1


@dataclass
class Verdict:
    blocked: bool
    score: float
    reasons: List[str] = field(default_factory=list)
    skeleton: str = ""
    known_shape: bool = False
    micros: float = 0.0


class SQLInjectionBlocked(Exception):
    def __init__(self, verdict: Verdict, sql: str):
        super().__init__(f"SQLGuard blocked a query ({', '.join(verdict.reasons)}; score={verdict.score:.2f})")
        self.verdict = verdict
        self.sql = sql


class QueryGuard:
    def __init__(self, model=None, threshold: float = 0.5, allowlist: Optional[set] = None,
                 use_heuristics: bool = True, use_ml: bool = True, trust_known_shapes: bool = True):
        self.model = model
        self.threshold = threshold
        self.allowlist = set(allowlist or ())
        self.use_heuristics = use_heuristics
        self.use_ml = use_ml and model is not None
        self.trust_known_shapes = trust_known_shapes
        self.learning = False
        self.log: List[dict] = []
        self._lock = threading.Lock()

    # ------------------------------------------------------------ persistence
    @classmethod
    def load(cls, model_path: Optional[str] = None, **kw) -> "QueryGuard":
        model = None
        try:
            import joblib
            model = joblib.load(model_path or DEFAULT_MODEL)
        except Exception:
            model = None
        return cls(model, **kw)

    def save_allowlist(self, path: str) -> None:
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(sorted(self.allowlist), fh, indent=1)

    def load_allowlist(self, path: str) -> None:
        with open(path, encoding="utf-8") as fh:
            self.allowlist |= set(json.load(fh))

    # ------------------------------------------------------------ core
    def learn(self, sql: str) -> None:
        with self._lock:
            self.allowlist.add(skeleton(sql))

    def inspect(self, sql: str, has_params: bool = False) -> Verdict:
        t0 = time.perf_counter()
        sk = skeleton(sql)
        if self.learning:
            self.learn(sql)
            return Verdict(False, 0.0, ["learning"], sk, True, (time.perf_counter() - t0) * 1e6)
        known = sk in self.allowlist
        if known and self.trust_known_shapes:
            return Verdict(False, 0.0, [], sk, True, (time.perf_counter() - t0) * 1e6)
        reasons: List[str] = []
        h = 0.0
        if self.use_heuristics:
            masked = mask_literals(sql)
            for name, rx, w in HEURISTICS:
                if rx.search(masked):
                    reasons.append(name)
                    h = max(h, w)
            if quote_imbalance(sql):
                reasons.append("quote_imbalance")
                h = max(h, 0.7)
        p = 0.0
        if self.use_ml and h < 0.9:
            p = float(self.model.predict_proba([sql])[0, 1])
            if p >= 0.5:
                reasons.append(f"ml={p:.2f}")
        thr = self.threshold
        if self.allowlist and not known:
            reasons.append("unknown_query_shape")
            thr = max(0.0, thr - 0.1)      # unseen structure: be more sensitive
        score = max(h, p)
        blocked = score >= thr and (h > 0 or p >= thr)
        return Verdict(blocked, round(score, 4), reasons, sk, known, (time.perf_counter() - t0) * 1e6)


# ---------------------------------------------------------------- DB-API wrapper
class GuardedCursor:
    def __init__(self, cursor, conn: "GuardedConnection"):
        self._cur = cursor
        self._conn = conn

    def _check(self, sql, params):
        v = self._conn.guard.inspect(sql, has_params=params is not None)
        if v.blocked or (v.reasons and v.reasons != ["learning"]):
            self._conn.events.append({"sql": sql[:500], "blocked": v.blocked, "score": v.score,
                                      "reasons": v.reasons, "time": time.time()})
        if v.blocked and self._conn.mode == "enforce":
            raise SQLInjectionBlocked(v, sql)

    def execute(self, sql, params=None):
        self._check(sql, params)
        return self._cur.execute(sql) if params is None else self._cur.execute(sql, params)

    def executemany(self, sql, seq):
        self._check(sql, seq)
        return self._cur.executemany(sql, seq)

    def __getattr__(self, name):
        return getattr(self._cur, name)

    def __iter__(self):
        return iter(self._cur)

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        close = getattr(self._cur, "close", None)
        if close:
            close()
        return False


class GuardedConnection:
    """Drop-in wrapper: `conn = GuardedConnection(psycopg2.connect(...), guard, mode="enforce")`."""

    def __init__(self, conn, guard: Optional[QueryGuard] = None, mode: str = "enforce"):
        assert mode in ("learn", "monitor", "enforce")
        self._conn = conn
        self.guard = guard or QueryGuard.load()
        self.mode = mode
        self.guard.learning = mode == "learn"
        self.events: List[dict] = []

    def set_mode(self, mode: str) -> None:
        self.mode = mode
        self.guard.learning = mode == "learn"

    def cursor(self, *a, **kw):
        return GuardedCursor(self._conn.cursor(*a, **kw), self)

    def execute(self, sql, params=None):   # sqlite3 convenience API
        cur = self.cursor()
        cur.execute(sql, params)
        return cur

    def __getattr__(self, name):
        return getattr(self._conn, name)

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return self._conn.__exit__(*exc) if hasattr(self._conn, "__exit__") else False
