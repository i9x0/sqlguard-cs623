"""Automatic prevention for Python: rewrite dynamic SQL into parameterized queries."""
from __future__ import annotations

import ast
from typing import List, Optional, Tuple

from ..models import Fix, SinkSite
from ..sqlfrag import parameterize
from ..analyzers.python_analyzer import flatten_python, _call_name

PLACEHOLDER = {
    "qmark": lambda i: "?",
    "format": lambda i: "%s",
    "dollar": lambda i: f"${i}",
    "named": lambda i: f":p{i}",
}


def _py_concat(pieces) -> str:
    out = []
    for k, t in pieces:
        out.append(repr(t) if k == "lit" else f"str({t})")
    return " + ".join(out)


def _py_str(s: str) -> str:
    return repr(s)


def _py_fstring(pieces: List[Tuple[str, str]]) -> str:
    body = []
    for k, t in pieces:
        if k == "lit":
            body.append(t.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
                        .replace("{", "{{").replace("}", "}}"))
        else:
            body.append("{" + t + "}")
    return 'f"' + "".join(body) + '"'


class _Splicer:
    """Apply byte-offset edits to source text expressed with (line, col) AST positions."""

    def __init__(self, source: str):
        self.src = source.encode("utf-8")
        self.starts = [0]
        for i, b in enumerate(self.src):
            if b == 10:
                self.starts.append(i + 1)
        self.edits = []

    def off(self, line, col):
        return self.starts[line - 1] + col

    def replace_node(self, node, text: str):
        self.edits.append((self.off(node.lineno, node.col_offset),
                           self.off(node.end_lineno, node.end_col_offset), text.encode("utf-8")))

    def replace_lines(self, first, last, text: str):
        a = self.starts[first - 1]
        b = self.starts[last] if last < len(self.starts) else len(self.src)
        self.edits.append((a, b, text.encode("utf-8")))

    def insert_before_line(self, line, text: str):
        a = self.starts[line - 1]
        self.edits.append((a, a, text.encode("utf-8")))

    def apply(self) -> str:
        out = self.src
        for a, b, t in sorted(self.edits, key=lambda e: e[0], reverse=True):
            out = out[:a] + t + out[b:]
        return out.decode("utf-8")


def make_fix(site: SinkSite, source: str, paramstyle: str) -> Optional[Fix]:
    call: ast.Call = getattr(site, "_call", None)
    sql_node = getattr(site, "_sql_node", None)
    if call is None or sql_node is None or not site.dynamic or site.taint == 0:
        return None
    defs = getattr(site, "_defs", {})
    name = _call_name(call)
    if name in ("text",) or (call.args and isinstance(call.args[0], ast.Call) and _call_name(call.args[0]) == "text"):
        paramstyle = "named"
    if name in ("fetch", "fetchrow", "fetchval") and paramstyle == "format":
        paramstyle = "dollar"
    parts = flatten_python(sql_node, defs)
    if all(k == "lit" for k, _ in parts) or not any(k == "lit" and t.strip() for k, t in parts):
        return None
    res = parameterize(parts, PLACEHOLDER[paramstyle], _py_concat, escape_percent=(paramstyle == "format"))
    if res is None or res.in_lists:
        return None
    pandas = name in ("read_sql", "read_sql_query")
    if site.has_params and res.params and not pandas:
        return None     # already passes params; merging is out of scope
    if pandas and any(k.arg == "params" for k in call.keywords):
        return None

    # ---- new SQL expression text
    tmpl_pieces = []
    chunks = res.template.split("<IDENT>")
    for i, ch in enumerate(chunks):
        if ch:
            tmpl_pieces.append(("lit", ch))
        if i < len(res.identifiers):
            tmpl_pieces.append(("expr", res.identifiers[i]))
    if res.identifiers:
        # identifiers are kept but validated; un-escape %% for f-string readability is not needed
        new_sql = _py_fstring(tmpl_pieces)
    else:
        new_sql = _py_str(res.template)

    if pandas:
        paramstyle = paramstyle if paramstyle != "dollar" else "format"
    if paramstyle == "named":
        params_txt = "{" + ", ".join(f"'p{i + 1}': {p}" for i, p in enumerate(res.params)) + "}"
    elif paramstyle == "dollar":
        params_txt = ", ".join(res.params)
    else:
        params_txt = "(" + ", ".join(res.params) + ("," if len(res.params) == 1 else "") + ")"

    sp = _Splicer(source)
    stmt = site._stmt
    touched_first = stmt.lineno
    touched_last = stmt.end_lineno
    arg0 = call.args[0] if call.args else None

    if isinstance(sql_node, ast.Name):
        ds = defs.get(sql_node.id, [])
        if not ds or ds[0].value is None:
            return None
        first = ds[0]
        if any(d.value is None for d in ds):
            return None
        col0 = first.stmt.col_offset
        if any(d.stmt.col_offset != col0 for d in ds):
            return None     # some definitions are inside branches: leave to a human
        if res.params or not res.identifiers:
            sp.replace_node(first.value, new_sql)
            for d in ds[1:]:
                sp.replace_lines(d.stmt.lineno, d.stmt.end_lineno, "")
        elif res.identifiers:
            pass  # guard only
        touched_first = min(touched_first, first.stmt.lineno)
        if res.params:
            if paramstyle == "named" and isinstance(arg0, ast.Call):
                sp.replace_node(arg0, f"{ast.unparse(arg0)}, {params_txt}")
            else:
                sp.replace_node(arg0 if arg0 is not None else sql_node,
                                f"{ast.unparse(arg0 if arg0 is not None else sql_node)}, {params_txt}")
        guard_line = first.stmt.lineno
        indent = " " * col0
    else:
        target = arg0 if arg0 is not None else sql_node
        if isinstance(target, ast.Call) and _call_name(target) == "text":
            new_arg = f"text({new_sql})"
        else:
            new_arg = new_sql
        if res.params and pandas:
            sp.replace_node(target, new_arg)
            last = call.args[-1] if call.args else target
            sp.edits.append((sp.off(call.end_lineno, call.end_col_offset - 1),
                             sp.off(call.end_lineno, call.end_col_offset - 1),
                             f", params={params_txt}".encode("utf-8")))
        elif res.params:
            sp.replace_node(target, f"{new_arg}, {params_txt}")
        elif res.identifiers:
            pass
        guard_line = stmt.lineno
        indent = " " * stmt.col_offset

    # Manual quote escaping (x = x.replace("'", "''") or x = expr.replace("'", "''")) has to go,
    # otherwise the bound value would be escaped twice.
    removed_escape = []
    for p in res.params:
        for d in defs.get(p, []):
            v = d.value
            is_escape = (isinstance(v, ast.Call) and isinstance(v.func, ast.Attribute)
                         and v.func.attr == "replace" and v.args
                         and isinstance(v.args[0], ast.Constant) and "'" in str(v.args[0].value)
                         and d.stmt.lineno < stmt.lineno)
            if not is_escape:
                continue
            inner = v.func.value
            if isinstance(inner, ast.Name) and inner.id == p:
                sp.replace_lines(d.stmt.lineno, d.stmt.end_lineno, "")      # x = x.replace(...)
            else:
                sp.replace_node(v, ast.get_source_segment(source, inner))   # x = expr.replace(...) -> x = expr
            touched_first = min(touched_first, d.stmt.lineno)
            removed_escape.append(p)
    if res.identifiers:
        guards = "".join(
            f"{indent}if not str({e}).isidentifier():\n{indent}    raise ValueError(\"invalid SQL identifier\")\n"
            for e in dict.fromkeys(res.identifiers))
        sp.insert_before_line(guard_line, guards)

    new_source = sp.apply()
    old_lines = source.splitlines(keepends=True)
    new_lines = new_source.splitlines(keepends=True)
    delta = len(new_lines) - len(old_lines)
    replacement = "".join(new_lines[touched_first - 1: touched_last + delta])
    kind = "parameterize" if res.params else "allowlist"
    expl = []
    if res.params:
        expl.append(f"Rewrote the query with {len(res.params)} bound parameter(s) ({paramstyle} style); "
                    "the driver now sends data separately from SQL code.")
    if removed_escape:
        expl.append("Removed manual quote escaping of " + ", ".join(removed_escape) +
                    " (bound parameters must not be pre-escaped).")
    if res.identifiers:
        expl.append("Identifier(s) " + ", ".join(dict.fromkeys(res.identifiers)) +
                    " cannot be bound as parameters; added a strict identifier check (allow-list pattern).")
    return Fix(touched_first, touched_last, replacement.rstrip("\n"), " ".join(expl), kind)


def fix_source(source: str, filename: str = "<string>", max_rounds: int = 5) -> Tuple[str, int]:
    """Apply every available fix to a whole Python file. Returns (new_source, n_fixed)."""
    from ..analyzers.python_analyzer import PythonAnalyzer
    total = 0
    done = set()
    for _ in range(max_rounds * 4):
        an = PythonAnalyzer(source, filename)
        sites = [s for s in an.analyze() if s.dynamic and s.taint >= 2]
        applied = False
        for s in sites:
            key = (s.sink, s.sql_expr)
            if key in done:
                continue
            done.add(key)
            fx = make_fix(s, source, an.paramstyle)
            if fx is None:
                continue
            lines = source.splitlines(keepends=True)
            new = "".join(lines[:fx.start_line - 1]) + fx.replacement + "\n" + "".join(lines[fx.end_line:])
            try:
                ast.parse(new)
            except SyntaxError:
                continue
            source = new
            total += 1
            applied = True
            break       # re-analyse after each fix (line numbers changed)
        if not applied:
            break
    return source, total
