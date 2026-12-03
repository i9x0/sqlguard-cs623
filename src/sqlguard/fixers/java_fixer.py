"""Automatic prevention for Java: rewrite Statement/concatenated SQL into PreparedStatement
(or bound arguments for JdbcTemplate / named parameters for JPA & Hibernate)."""
from __future__ import annotations

import re
from typing import List, Optional, Tuple

from ..models import Fix, SinkSite
from ..sqlfrag import parameterize

MARK = "\x01"
STATEMENT_SINKS = {"executeQuery", "executeUpdate", "execute", "executeLargeUpdate"}
PREPARE_SINKS = {"prepareStatement", "prepareCall"}
TEMPLATE_SINKS = {"queryForList", "queryForObject", "queryForMap", "queryForRowSet", "query", "update",
                  "queryForLong", "queryForInt", "batchUpdate"}
JPA_SINKS = {"createQuery", "createNativeQuery", "createSQLQuery"}


def _jlit(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n").replace("\t", "\\t") + '"'


def _java_concat(pieces) -> str:
    return " + ".join(_jlit(t) if k == "lit" else t for k, t in pieces)


def _call_span(text: str, start: int) -> Optional[Tuple[int, int, List[Tuple[int, int]]]]:
    """Given index of '(' return (open, close, [arg spans]) respecting strings/chars/nesting."""
    depth, i, n = 0, start, len(text)
    args, arg_start = [], start + 1
    while i < n:
        c = text[i]
        if c in "\"'":
            j = i + 1
            while j < n and text[j] != c:
                j += 2 if text[j] == "\\" else 1
            i = j + 1
            continue
        if c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
            if depth == 0:
                args.append((arg_start, i))
                return start, i, args
        elif c == "," and depth == 1:
            args.append((arg_start, i))
            arg_start = i + 1
        i += 1
    return None


def _stmt_semicolon(text: str, i: int) -> Optional[int]:
    """Index of the ';' ending the statement that starts at i (skips string/char literals and nesting)."""
    depth, n = 0, len(text)
    while i < n:
        c = text[i]
        if c in "\"'":
            j = i + 1
            while j < n and text[j] != c:
                j += 2 if text[j] == "\\" else 1
            i = j + 1
            continue
        if c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
        elif c == ";" and depth == 0:
            return i
        i += 1
    return None


def make_fix(site: SinkSite, source: str) -> Optional[Fix]:
    inv = getattr(site, "_inv", None)
    parts = getattr(site, "_parts", None)
    if inv is None or not parts or not site.dynamic or site.taint < 2:
        return None
    member = inv.member
    if member not in STATEMENT_SINKS | PREPARE_SINKS | TEMPLATE_SINKS | JPA_SINKS:
        return None
    if not any(k == "lit" and t.strip() for k, t in parts):
        return None
    named = member in JPA_SINKS
    res = parameterize(parts, (lambda i: f":p{i}") if named else (lambda i: MARK), _java_concat)
    if res is None or res.in_lists:
        return None

    lines = source.splitlines()
    text = source
    line_starts = [0]
    for ln in lines:
        line_starts.append(line_starts[-1] + len(ln) + 1)

    # locate the sink call text: search from the reported line for `member(`
    sink_line = site.line
    pos = None
    for ln in range(sink_line, min(sink_line + 8, len(lines)) + 1):
        m = re.search(r"\b" + re.escape(member) + r"\s*\(", lines[ln - 1])
        if m:
            pos = line_starts[ln - 1] + m.end() - 1
            sink_line = ln
            break
    if pos is None:
        return None
    span = _call_span(text, pos)
    if span is None:
        return None
    open_i, close_i, args = span
    a0s, a0e = args[0]
    arg0 = text[a0s:a0e].strip()

    # ---- build the new SQL string literal (identifiers re-inserted by concatenation)
    chunks = res.template.split("<IDENT>")
    pieces = []
    for i, ch in enumerate(chunks):
        pieces.append(_jlit(ch))
        if i < len(res.identifiers):
            pieces.append(res.identifiers[i])
    new_sql_expr = " + ".join(p for p in pieces if p != '""') or '""'
    # parameter indexes: count every '?' (pre-existing placeholders) and our markers in order
    order, qn = [], 0
    for ch in res.template:
        if ch == "?":
            qn += 1
        elif ch == MARK:
            qn += 1
            order.append(qn)
    new_sql_expr = new_sql_expr.replace(MARK, "?")

    edits = []          # (start, end, text)
    first_line = sink_line
    decl_var = None
    if re.fullmatch(r"[A-Za-z_]\w*", arg0):
        decl_var = arg0
        # declaration `String var = ...;` (may span lines) before the sink, not re-assigned in between
        decl_ln = None
        for ln in range(sink_line - 1, 0, -1):
            L = lines[ln - 1]
            if re.search(r"\b" + re.escape(decl_var) + r"\s*(\+=|=(?!=))", L) and not re.search(
                    r"\bString\s+" + re.escape(decl_var) + r"\s*=", L):
                return None     # re-assigned: leave to a human
            if re.search(r"\bString\s+" + re.escape(decl_var) + r"\s*=", L):
                decl_ln = ln
                break
        if decl_ln is None:
            return None
        m = re.search(r"\bString\s+" + re.escape(decl_var) + r"\s*=\s*", lines[decl_ln - 1])
        s0 = line_starts[decl_ln - 1] + m.end()
        e0 = _stmt_semicolon(text, s0)
        if e0 is None:
            return None
        edits.append((s0, e0, new_sql_expr))
        first_line = decl_ln
        sql_ref = decl_var
    else:
        edits.append((a0s, a0e, (" " if text[a0s:a0s + 1] == " " else "") + new_sql_expr))
        sql_ref = None

    stmt_end = text.find(";", close_i)
    last_line = text.count("\n", 0, stmt_end) + 1
    indent = re.match(r"\s*", lines[sink_line - 1]).group(0)
    params = res.params

    if member == "batchUpdate" and len(args) == 1:
        if params:
            edits.append((close_i, close_i, ", java.util.Collections.singletonList(new Object[] {"
                          + ", ".join(params) + "})"))
    elif member in TEMPLATE_SINKS:
        if params:
            edits.append((close_i, close_i, ", " + ", ".join(params)))
    elif member in JPA_SINKS:
        if params:
            edits.append((close_i + 1, close_i + 1,
                          "".join(f'.setParameter("p{i + 1}", {p})' for i, p in enumerate(params))))
    elif member in PREPARE_SINKS:
        if params:
            line_txt = lines[sink_line - 1]
            mv = re.search(r"(\w+)\s*=\s*(?:\([\w.]+\)\s*)?[\w.]*\s*\.?\s*" + member, line_txt) or \
                re.search(r"(\w+)\s*=\s*$", lines[sink_line - 2] if sink_line >= 2 else "")
            if not mv:
                # multi-line declaration: look back a couple of lines for "X =" ending
                for k in range(1, 4):
                    if sink_line - k >= 1:
                        mv = re.search(r"(\w+)\s*=\s*$", lines[sink_line - 1 - k])
                        if mv:
                            break
            if not mv:
                return None
            ps = mv.group(1)
            ins = "".join(f"\n{indent}{ps}.setObject({order[i]}, {p});" for i, p in enumerate(params))
            edits.append((stmt_end + 1, stmt_end + 1, ins))
    else:  # Statement.executeXxx(sql) -> PreparedStatement
        if not params:
            pass
        else:
            q = inv.qualifier or ""
            before = text[line_starts[sink_line - 1]:pos]
            conn = None
            mm = re.search(r"([\w.]+)\s*\.\s*createStatement\s*\(\s*\)\s*\.\s*" + member + r"\s*$", before.rstrip())
            if mm:
                conn = mm.group(1)
                call_start = line_starts[sink_line - 1] + mm.start(1)
            else:
                stv = q.split(".")[-1] if q else None
                if not stv:
                    return None
                for ln in range(sink_line - 1, 0, -1):
                    m2 = re.search(r"\b" + re.escape(stv) + r"\s*=\s*([\w.]+)\s*\.\s*createStatement\s*\(", lines[ln - 1])
                    if m2:
                        conn = m2.group(1)
                        break
                if conn is None:
                    conn = f"{stv}.getConnection()"     # java.sql.Statement#getConnection()
                m3 = re.search(r"\b" + re.escape(stv) + r"\s*\.\s*" + member + r"\s*$", before.rstrip())
                if not m3:
                    return None
                call_start = line_starts[sink_line - 1] + m3.start()
            if member == "addBatch":
                return None
            ps = f"__sqlguardPs{sink_line}"
            prefix = text[line_starts[sink_line - 1]:call_start]
            stmt_line_start = line_starts[sink_line - 1]
            sql_text = new_sql_expr if sql_ref is None else sql_ref
            new_stmt = (f"{indent}java.sql.PreparedStatement {ps} = {conn}.prepareStatement({sql_text});\n" +
                        "".join(f"{indent}{ps}.setObject({order[i]}, {p});\n" for i, p in enumerate(params)) +
                        f"{prefix}{ps}.{member}(){text[close_i + 1:stmt_end + 1]}")
            edits = [e for e in edits if not (a0s <= e[0] <= close_i)]
            edits.append((stmt_line_start, stmt_end + 1, new_stmt))

    if res.identifiers:
        guard_ln = first_line
        g_indent = re.match(r"\s*", lines[guard_ln - 1]).group(0)
        guards = "".join(
            f'{g_indent}if (!String.valueOf({x}).matches("[A-Za-z_][A-Za-z0-9_]*")) '
            f'throw new IllegalArgumentException("invalid SQL identifier");\n' for x in dict.fromkeys(res.identifiers))
        edits.append((line_starts[guard_ln - 1], line_starts[guard_ln - 1], guards))

    new_text = text
    for a, b, t in sorted(edits, key=lambda e: e[0], reverse=True):
        new_text = new_text[:a] + t + new_text[b:]
    new_lines = new_text.splitlines()
    delta = len(new_lines) - len(lines)
    replacement = "\n".join(new_lines[first_line - 1:last_line + delta])
    expl = []
    if params:
        how = {"TEMPLATE": "JdbcTemplate bind arguments", "JPA": "named query parameters (setParameter)"}
        kind = "TEMPLATE" if member in TEMPLATE_SINKS else ("JPA" if member in JPA_SINKS else "PS")
        expl.append(f"Rewrote the query with {len(params)} bound parameter(s) using "
                    f"{how.get(kind, 'a PreparedStatement with setObject()')}.")
    if res.identifiers:
        expl.append("Identifiers cannot be bound; added a strict identifier pattern check.")
    return Fix(first_line, last_line, replacement, " ".join(expl),
               "prepared_statement" if params else "allowlist")
