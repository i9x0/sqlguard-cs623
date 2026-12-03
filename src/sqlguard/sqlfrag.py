"""Language-agnostic reasoning about a dynamically built SQL string.

A dynamically built query is represented as a list of *parts*::

    [("lit", "SELECT * FROM users WHERE name = '"), ("expr", "name"), ("lit", "'")]

`parameterize()` turns those parts into a placeholder template plus the list of
parameter expressions, handling quoted literals, LIKE wildcards, numeric
contexts, and refusing identifier positions (which cannot be bound).
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Callable, List, Optional, Sequence, Tuple

Part = Tuple[str, str]  # ("lit", text) | ("expr", source_text)

_MARK = "\x00{}\x00"
_MARK_RE = re.compile(r"\x00(\d+)\x00")

# keywords after which a bare (unquoted) value is an identifier, not a literal
_IDENT_KW = re.compile(
    r"(ORDER\s+BY|GROUP\s+BY|FROM|JOIN|INTO|UPDATE|TABLE|SELECT|DISTINCT|AS|CALL|EXEC|EXECUTE|\.)\s*$", re.I)
_CLAUSE_KW = re.compile(
    r"\b(ORDER\s+BY|GROUP\s+BY|SELECT|WHERE|SET|VALUES|HAVING|ON|LIMIT|OFFSET|FROM|JOIN|INTO|UPDATE|IN)\b", re.I)
_IN_LIST = re.compile(r"\bIN\s*\(\s*$", re.I)


@dataclass
class ParamResult:
    template: str
    params: List[str]
    identifiers: List[str]      # expressions found in identifier position (not parameterizable)
    in_lists: List[str]         # expressions spliced into IN (...) lists


def is_identifier_position(before: str, after: str) -> bool:
    """Is a value placed between `before` and `after` (outside quotes) an SQL identifier?"""
    b = before.rstrip()
    a = after.lstrip()
    if re.match(r"(ASC|DESC)\b", a, re.I):
        return True
    if _IDENT_KW.search(b):
        return True
    if b.endswith(","):
        kws = list(_CLAUSE_KW.finditer(b))
        if kws and re.match(r"(ORDER\s+BY|GROUP\s+BY|SELECT)", kws[-1].group(1), re.I):
            return True
    return False


def parameterize(parts: Sequence[Part], placeholder: Callable[[int], str],
                 concat: Callable[[List[Tuple[str, str]]], str],
                 escape_percent: bool = False) -> Optional[ParamResult]:
    """Convert parts to (template, params).

    placeholder(i) -> placeholder text for the i-th (1-based) parameter.
    concat(pieces) -> language expression concatenating pieces [("lit", s)|("expr", e)];
                      used when a value is only part of a quoted SQL literal.
    Returns None when the query cannot be expressed safely (e.g. adjacent values).
    """
    exprs: List[str] = []
    s = []
    for kind, text in parts:
        if kind == "lit":
            s.append(text)
        else:
            s.append(_MARK.format(len(exprs)))
            exprs.append(text)
    sql = "".join(s)
    if not exprs:
        return ParamResult(sql, [], [], [])

    out: List[str] = []
    params: List[str] = []
    idents: List[str] = []
    in_lists: List[str] = []
    i = 0
    n = len(sql)
    outside_buf = []   # text emitted outside quotes so far (for context checks)

    last_ph = [False]

    def emit(t: str, ph: bool = False):
        out.append(t)
        outside_buf.append(t)
        if ph or t.strip():
            last_ph[0] = ph

    while i < n:
        ch = sql[i]
        if ch in ("'", '"') and _quote_is_literal(sql, i, ch):
            # quoted SQL literal: find its end (doubled quote = escaped quote)
            j = i + 1
            pieces: List[Tuple[str, str]] = []
            cur = []
            while j < n:
                if sql[j] == ch:
                    if j + 1 < n and sql[j + 1] == ch:
                        cur.append(ch)
                        j += 2
                        continue
                    break
                m = _MARK_RE.match(sql, j)
                if m:
                    if cur:
                        pieces.append(("lit", "".join(cur)))
                        cur = []
                    pieces.append(("expr", exprs[int(m.group(1))]))
                    j = m.end()
                    continue
                cur.append(sql[j])
                j += 1
            if cur:
                pieces.append(("lit", "".join(cur)))
            literal_has_expr = any(k == "expr" for k, _ in pieces)
            if literal_has_expr:
                params.append(concat(pieces) if len(pieces) > 1 else pieces[0][1])
                emit(placeholder(len(params)), ph=True)
            else:
                raw = sql[i:j + 1]
                emit(raw.replace("%", "%%") if escape_percent else raw)
            i = j + 1
            continue
        m = _MARK_RE.match(sql, i)
        if m:
            e = exprs[int(m.group(1))]
            before = "".join(outside_buf)
            after = _MARK_RE.sub("X", sql[m.end():m.end() + 40])
            if _IN_LIST.search(before):
                in_lists.append(e)
                emit("<IN-LIST>")
            elif is_identifier_position(before, after):
                idents.append(e)
                emit("<IDENT>")
            else:
                if last_ph[0]:
                    return None          # two values glued together: cannot bind safely
                params.append(e)
                emit(placeholder(len(params)), ph=True)
            i = m.end()
            continue
        emit(ch.replace("%", "%%") if (escape_percent and ch == "%") else ch)
        i += 1
    return ParamResult("".join(out), params, idents, in_lists)


def _quote_is_literal(sql: str, i: int, ch: str) -> bool:
    # double quotes are identifiers in standard SQL, but MySQL/SQLite also accept them as
    # string literals; treat "..." as a literal only if it contains a marker.
    if ch == "'":
        return True
    end = sql.find('"', i + 1)
    return end != -1 and _MARK_RE.search(sql[i:end]) is not None
