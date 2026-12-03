"""Parser-based (esprima) SQL-injection analyzer and fixer for JavaScript (Node.js).

Covers Express request sources, closures (callbacks inherit the enclosing
environment), template literals, string concatenation, builders, mysql / pg /
sqlite3 / sequelize / knex / postgres.js sinks.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Set, Tuple

import esprima

from ..models import (Fix, SinkSite, TAINT_NONE, TAINT_SANITIZED, TAINT_UNKNOWN, TAINT_PARAM,
                      TAINT_SOURCE, static_score_for, rule_id_for, message_for)
from ..sqlfrag import parameterize

SINKS = {"query", "execute", "raw", "all", "get", "run", "exec", "each", "prepare", "unsafe", "whereRaw",
         "orderByRaw", "havingRaw", "joinRaw", "fromRaw", "selectRaw"}
WEAK_SINKS = {"get", "run", "all", "each", "exec", "prepare", "execute"}
SOURCE_ROOTS = {"req", "request"}
NON_TAINT_PARAMS = {"res", "response", "next", "cb", "callback", "done", "err", "error", "resolve", "reject"}
SANITIZERS = {"parseInt", "parseFloat", "Number", "Boolean", "isNaN", "escape", "escapeId", "format"}
SQL_KW = re.compile(r"\b(SELECT|INSERT|UPDATE|DELETE|WITH|CREATE|DROP|ALTER|REPLACE|CALL|EXEC|MERGE|TRUNCATE|WHERE|FROM)\b", re.I)


@dataclass
class V:
    taint: int = TAINT_NONE
    sources: Set[str] = field(default_factory=set)
    escaped: bool = False
    construction: str = "unknown"
    stringy: bool = False
    src_obj: bool = False

    def merge(self, o: "V") -> "V":
        rank = {"constant": 0, "parameterized": 0, "unknown": 1, "builder": 2, "concat": 3, "template": 3}
        cons = self.construction if rank.get(self.construction, 1) >= rank.get(o.construction, 1) else o.construction
        return V(max(self.taint, o.taint), self.sources | o.sources, self.escaped or o.escaped, cons,
                 self.stringy or o.stringy, self.src_obj or o.src_obj)


CONST = V(TAINT_NONE, set(), False, "constant", True)


def _n(node, attr, default=None):
    return getattr(node, attr, default) if node is not None else default


def _member_chain(node) -> List[str]:
    out = []
    while node is not None and node.type in ("MemberExpression", "CallExpression"):
        if node.type == "CallExpression":
            node = node.callee
            continue
        p = node.property
        if node.computed:
            out.append(p.value if p.type == "Literal" else "[]")
        else:
            out.append(p.name)
        node = node.object
    if node is not None and node.type == "Identifier":
        out.append(node.name)
    elif node is not None and node.type == "ThisExpression":
        out.append("this")
    return list(reversed(out))


class JSAnalyzer:
    language = "javascript"

    def __init__(self, source: str, filename: str = "<string>"):
        self.source = source
        self.filename = filename
        self.lines = source.splitlines()
        opts = {"range": True, "loc": True, "tolerant": True}
        src = source
        if src.startswith("#!"):
            src = "//" + src[2:]
        try:
            self.ast = esprima.parseScript(src, opts)
        except Exception:
            self.ast = esprima.parseModule(src, opts)
        self.paramstyle = "dollar" if re.search(r"require\(\s*['\"](pg|pg-promise|postgres)['\"]\s*\)|from\s+['\"]pg['\"]",
                                                source) else "qmark"
        self.sites: List[SinkSite] = []
        self.funcs: Dict[str, object] = {}
        self._defs: Dict[str, list] = {}

    def analyze(self) -> List[SinkSite]:
        env: Dict[str, V] = {}
        for st in self.ast.body:
            if st.type == "FunctionDeclaration" and st.id:
                self.funcs[st.id.name] = st
        self._block(self.ast.body, env, False, None)
        uniq = {}
        for s in self.sites:
            uniq[(s.line, s.col)] = s
        self.sites = sorted(uniq.values(), key=lambda s: (s.line, s.col))
        return self.sites

    # ------------------------------------------------------------ functions
    def _function(self, fn, outer_env: Dict[str, V]):
        env = dict(outer_env)
        defs_backup = self._defs
        self._defs = {k: list(v) for k, v in defs_backup.items()}
        for i, p in enumerate(fn.params or []):
            name = p.name if p.type == "Identifier" else (p.left.name if p.type == "AssignmentPattern" and p.left.type == "Identifier" else None)
            if p.type == "ObjectPattern":
                for prop in p.properties:
                    if prop.value and prop.value.type == "Identifier":
                        env[prop.value.name] = V(TAINT_PARAM, {prop.value.name})
                continue
            if not name:
                continue
            if name in SOURCE_ROOTS:
                env[name] = V(TAINT_SOURCE, {name}, src_obj=True)
            elif name in NON_TAINT_PARAMS:
                env[name] = V(TAINT_NONE)
            elif name in ("rows", "results", "result", "data", "row", "records"):
                env[name] = V(TAINT_UNKNOWN, {name})
            else:
                env[name] = V(TAINT_PARAM, {name})
        self._fn_stack.append(fn)
        body = fn.body
        if body.type == "BlockStatement":
            self._block(body.body, env, False, fn)
        else:
            self._sinks_in(body, env, fn)
            self._eval(body, env)
        self._fn_stack.pop()
        self._defs = defs_backup

    _fn_stack: list = []

    # ------------------------------------------------------------ statements
    def _block(self, stmts, env, weak, fn):
        for st in stmts or []:
            self._stmt(st, env, weak, fn)

    def _assign(self, env, name, v, weak):
        env[name] = env[name].merge(v) if (weak and name in env) else v

    def _stmt(self, st, env, weak, fn):
        if st is None:
            return
        t = st.type
        if t == "FunctionDeclaration":
            self._function(st, env)
            return
        self._sinks_in(st, env, fn)
        if t == "VariableDeclaration":
            for d in st.declarations:
                if d.init is None:
                    continue
                v = self._eval(d.init, env)
                if d.id.type == "Identifier":
                    self._assign(env, d.id.name, v, weak)
                    self._defs.setdefault(d.id.name, []).append(d)
                elif d.id.type == "ObjectPattern":
                    for prop in d.id.properties:
                        if getattr(prop, "value", None) is not None and prop.value.type == "Identifier":
                            self._assign(env, prop.value.name, V(v.taint, set(v.sources), v.escaped), weak)
                elif d.id.type == "ArrayPattern":
                    for el in d.id.elements:
                        if el is not None and el.type == "Identifier":
                            self._assign(env, el.name, V(v.taint, set(v.sources), v.escaped), weak)
        elif t == "ExpressionStatement":
            self._expr_stmt(st.expression, env, weak, st)
        elif t == "IfStatement":
            g = self._guard(st)
            if g:
                for name in g:
                    if name in env and env[name].taint > TAINT_SANITIZED:
                        env[name] = V(TAINT_SANITIZED, set(env[name].sources))
                return
            self._stmt(st.consequent, env, True, fn)
            self._stmt(st.alternate, env, True, fn)
        elif t == "BlockStatement":
            self._block(st.body, env, weak, fn)
        elif t in ("ForStatement", "WhileStatement", "DoWhileStatement", "ForInStatement", "ForOfStatement"):
            if t in ("ForOfStatement", "ForInStatement"):
                it = self._eval(st.right, env)
                left = st.left
                if left.type == "VariableDeclaration":
                    left = left.declarations[0].id
                if left.type == "Identifier":
                    self._assign(env, left.name, V(it.taint, set(it.sources), it.escaped), True)
            if t == "ForStatement" and st.init is not None and st.init.type == "VariableDeclaration":
                self._stmt(st.init, env, True, fn)
            for _ in range(2):
                self._stmt(st.body, env, True, fn)
        elif t == "TryStatement":
            self._stmt(st.block, env, weak, fn)
            if st.handler:
                self._stmt(st.handler.body, env, True, fn)
            if st.finalizer:
                self._stmt(st.finalizer, env, weak, fn)
        elif t == "SwitchStatement":
            for c in st.cases:
                self._block(c.consequent, env, True, fn)
        elif t == "ReturnStatement":
            if st.argument is not None:
                self._eval(st.argument, env)

    def _expr_stmt(self, e, env, weak, st):
        if e.type == "AssignmentExpression" and e.left.type == "Identifier":
            v = self._eval(e.right, env)
            name = e.left.name
            if e.operator == "=":
                self._assign(env, name, v, weak)
            elif e.operator == "+=":
                old = env.get(name, V(TAINT_UNKNOWN))
                nv = old.merge(v)
                nv.stringy = old.stringy or v.stringy
                nv.construction = "constant" if (old.construction == "constant" and v.construction == "constant") else "builder"
                if nv.taint == TAINT_NONE:
                    nv.construction = "constant"
                env[name] = nv
            self._defs.setdefault(name, []).append(st)
        elif e.type == "AssignmentExpression":
            v = self._eval(e.right, env)       # obj.prop = value  -> taint the root object (weak)
            root = _member_chain(e.left)[:1] if e.left.type == "MemberExpression" else []
            if root and root[0] in env and v.taint:
                env[root[0]] = env[root[0]].merge(v)
        elif e.type == "CallExpression":
            callee = e.callee
            if callee.type == "MemberExpression" and not callee.computed and callee.property.name in ("push", "unshift", "concat") \
                    and callee.object.type == "Identifier":
                v = V()
                for a in e.arguments:
                    v = v.merge(self._eval(a, env))
                n = callee.object.name
                env[n] = env.get(n, V()).merge(v)
                self._defs.setdefault(n, []).append(st)
            self._eval(e, env)
        else:
            self._eval(e, env)

    def _guard(self, st) -> List[str]:
        cons = st.consequent
        body = cons.body if cons.type == "BlockStatement" else [cons]
        if st.alternate is not None or not body or not all(b.type in ("ThrowStatement", "ReturnStatement") for b in body):
            return []
        test = st.test
        if test.type == "UnaryExpression" and test.operator == "!" and test.argument.type == "CallExpression":
            c = test.argument
            if c.callee.type == "MemberExpression" and not c.callee.computed:
                m = c.callee.property.name
                if m in ("includes", "has", "hasOwnProperty") and c.arguments and c.arguments[0].type == "Identifier":
                    return [c.arguments[0].name]
                if m == "test" and c.arguments:
                    a = c.arguments[0]
                    if a.type == "CallExpression" and a.callee.type == "Identifier" and a.callee.name == "String" and a.arguments:
                        a = a.arguments[0]
                    return [a.name] if a.type == "Identifier" else []
            if c.callee.type == "Identifier" and c.callee.name in ("isValid", "validate", "isInt", "isNumeric") and \
                    c.arguments and c.arguments[0].type == "Identifier":
                return [c.arguments[0].name]
        if test.type == "CallExpression" and test.callee.type == "Identifier" and test.callee.name == "isNaN" and test.arguments \
                and test.arguments[0].type == "Identifier":
            return [test.arguments[0].name]
        return []

    # ------------------------------------------------------------ expressions
    def _eval(self, e, env) -> V:
        if e is None:
            return V()
        t = e.type
        if t == "Literal":
            return CONST if isinstance(e.value, str) else V(TAINT_NONE, set(), False, "constant")
        if t == "TemplateLiteral":
            v = V(TAINT_NONE, set(), False, "constant", True)
            for ex in e.expressions:
                v = v.merge(self._eval(ex, env))
            v.stringy = True
            v.construction = "template" if v.taint > TAINT_NONE else "constant"
            return v
        if t == "Identifier":
            if e.name in env:
                return env[e.name]
            if e.name in ("undefined", "null"):
                return V(TAINT_NONE)
            return V(TAINT_UNKNOWN)
        if t == "BinaryExpression":
            l, r = self._eval(e.left, env), self._eval(e.right, env)
            v = l.merge(r)
            if e.operator == "+" and (l.stringy or r.stringy):
                v.stringy = True
                v.construction = "concat" if v.taint > TAINT_NONE else "constant"
            elif e.operator in ("-", "*", "/", "%", "|", "&", "<<", ">>"):
                return V(TAINT_SANITIZED if v.taint else TAINT_NONE)
            elif e.operator in ("==", "===", "!=", "!==", "<", ">", "<=", ">=", "in", "instanceof"):
                return V(TAINT_NONE)
            return v
        if t == "LogicalExpression":
            return self._eval(e.left, env).merge(self._eval(e.right, env))
        if t == "ConditionalExpression":
            return self._eval(e.consequent, env).merge(self._eval(e.alternate, env))
        if t == "MemberExpression":
            chain = _member_chain(e)
            if chain and chain[0] in SOURCE_ROOTS and (chain[0] not in env or env[chain[0]].src_obj):
                return V(TAINT_SOURCE, {".".join(chain[:3])}, stringy=False)
            obj = self._eval(e.object, env)
            return V(obj.taint, set(obj.sources), obj.escaped, "unknown", False, obj.src_obj and len(chain) <= 2)
        if t == "CallExpression":
            return self._call(e, env)
        if t == "AwaitExpression":
            return self._eval(e.argument, env)
        if t in ("ArrayExpression",):
            v = V(TAINT_NONE, set(), False, "constant")
            for x in e.elements:
                if x is not None:
                    v = v.merge(self._eval(x, env))
            return v
        if t == "ObjectExpression":
            v = V(TAINT_NONE, set(), False, "constant")
            for p in e.properties:
                if getattr(p, "value", None) is not None:
                    v = v.merge(self._eval(p.value, env))
            return v
        if t in ("ArrowFunctionExpression", "FunctionExpression"):
            self._function(e, env)
            return V(TAINT_NONE)
        if t == "AssignmentExpression":
            self._expr_stmt(e, env, False, e)
            return self._eval(e.right, env)
        if t == "NewExpression":
            v = V()
            for a in e.arguments:
                v = v.merge(self._eval(a, env))
            return V(v.taint, v.sources, v.escaped, "unknown", v.stringy)
        if t == "UnaryExpression":
            return V(TAINT_NONE) if e.operator in ("!", "typeof", "void", "-", "+", "~") else self._eval(e.argument, env)
        if t == "SequenceExpression":
            v = V()
            for x in e.expressions:
                v = self._eval(x, env)
            return v
        if t == "SpreadElement":
            return self._eval(e.argument, env)
        return V(TAINT_UNKNOWN)

    def _call(self, e, env) -> V:
        callee = e.callee
        args = [self._eval(a, env) for a in e.arguments]
        av = V()
        for a in args:
            av = av.merge(a)
        if callee.type == "Identifier":
            name = callee.name
            if name in ("parseInt", "parseFloat", "Number", "Boolean"):
                return V(TAINT_SANITIZED if av.taint else TAINT_NONE, av.sources)
            if name == "String":
                return V(av.taint, av.sources, av.escaped, av.construction, True)
            if name in self.funcs:
                return V(av.taint, av.sources, av.escaped, "unknown", av.stringy)
            return V(max(av.taint, TAINT_UNKNOWN) if av.taint else TAINT_UNKNOWN, av.sources, av.escaped, "unknown")
        if callee.type == "MemberExpression":
            m = callee.property.name if not callee.computed else ""
            chain = _member_chain(callee)
            recv = self._eval(callee.object, env)
            if chain and chain[0] in SOURCE_ROOTS and (chain[0] not in env or env[chain[0]].src_obj):
                return V(TAINT_SOURCE, {".".join(chain[:3])})
            if chain and chain[0] == "Math":
                return V(TAINT_SANITIZED if av.taint else TAINT_NONE)
            if m in ("escape", "escapeId") or (chain[:2] in (["SqlString", "escape"], ["mysql", "escape"])):
                return V(TAINT_SANITIZED if av.taint else TAINT_NONE, av.sources, True)
            if m in ("join",):
                v = recv.merge(av)
                v.stringy = True
                v.construction = "builder" if v.taint else "constant"
                return v
            if m == "concat" and recv.stringy:
                v = recv.merge(av)
                v.construction = "concat" if v.taint else "constant"
                return v
            if m == "replace" and recv.taint:
                v = V(recv.taint, set(recv.sources), recv.escaped, recv.construction, recv.stringy)
                if e.arguments and e.arguments[0].type == "Literal" and "'" in str(e.arguments[0].value):
                    v.escaped = True
                if e.arguments and getattr(e.arguments[0], "regex", None) and "'" in e.arguments[0].regex.pattern:
                    v.escaped = True
                return v
            if m in ("trim", "toLowerCase", "toUpperCase", "toString", "slice", "substring", "substr", "split",
                     "padStart", "padEnd", "normalize", "trimStart", "trimEnd", "replaceAll"):
                return V(recv.taint, set(recv.sources), recv.escaped, recv.construction if m in ("trim",) else "unknown",
                         recv.stringy)
            if m in ("includes", "test", "indexOf", "startsWith", "endsWith", "has", "isArray", "hasOwnProperty"):
                return V(TAINT_NONE)
            if m in SINKS:
                return V(TAINT_UNKNOWN, {"db"})
            if m in ("stringify", "parse") and chain[:1] == ["JSON"]:
                return V(av.taint, av.sources)
            t = max(recv.taint, av.taint)
            return V(t if t else TAINT_UNKNOWN, recv.sources | av.sources, recv.escaped or av.escaped, "unknown")
        return V(max(av.taint, TAINT_UNKNOWN), av.sources)

    # ------------------------------------------------------------ sinks
    def _sinks_in(self, st, env, fn):
        for call in self._calls(st):
            callee = call.callee
            if callee.type != "MemberExpression" or callee.computed:
                continue
            m = callee.property.name
            if m not in SINKS or not call.arguments:
                continue
            sql = call.arguments[0]
            if sql.type in ("ArrowFunctionExpression", "FunctionExpression", "ObjectExpression", "ArrayExpression"):
                continue
            val = self._eval(sql, env)
            parts = self._flatten(sql, env)
            lit_text = " ".join(t for k, t in parts if k == "lit")
            has_sql = bool(SQL_KW.search(lit_text))
            if m in WEAK_SINKS and not has_sql:
                continue
            if not has_sql and val.taint < TAINT_PARAM:
                continue
            chain = _member_chain(callee)
            if chain and chain[0] in SOURCE_ROOTS:
                continue
            cons = val.construction if val.taint > TAINT_NONE else "constant"
            second = call.arguments[1] if len(call.arguments) > 1 else None
            has_params = second is not None and (second.type in ("ArrayExpression", "Identifier") or (
                second.type == "ObjectExpression" and any(
                    getattr(p.key, "name", getattr(p.key, "value", "")) in ("replacements", "bind", "values")
                    for p in second.properties)))
            if cons == "constant" and has_params:
                cons = "parameterized"
            ident = False
            if val.taint > TAINT_NONE and any(k == "expr" for k, _ in parts):
                r = parameterize(parts, lambda i: "?", lambda p: "x")
                ident = bool(r and r.identifiers)
            site = SinkSite(file=self.filename, language="javascript", line=call.loc.start.line,
                            col=call.loc.start.column, end_line=call.loc.end.line, end_col=call.loc.end.column,
                            sink=".".join(chain[-2:]) if chain else m,
                            sql_expr=self.source[sql.range[0]:sql.range[1]][:300], construction=cons,
                            taint=val.taint if cons not in ("constant", "parameterized") else TAINT_NONE,
                            taint_sources=sorted(val.sources), escaped=val.escaped, identifier_context=ident,
                            has_params=has_params)
            site.slice_code = self._slice(sql, call, fn)
            site.static_score = static_score_for(site.construction, site.taint, ident, site.escaped)
            site.rule_id = rule_id_for("javascript", site.construction, ident)
            site.message = message_for(site)
            site._call, site._sql, site._parts, site._stmt = call, sql, parts, st
            site._defs = {k: list(v) for k, v in self._defs.items()}
            self.sites.append(site)

    def _calls(self, node):
        """Call expressions in this statement, not descending into nested functions or nested statements."""
        out = []
        compound = node.type in ("IfStatement", "WhileStatement", "DoWhileStatement", "ForStatement",
                                 "ForOfStatement", "ForInStatement", "TryStatement", "BlockStatement",
                                 "SwitchStatement", "LabeledStatement")
        if compound:
            roots = [getattr(node, k, None) for k in ("test", "right", "discriminant")]
        else:
            roots = [node]
        stack = [(r, r is node) for r in roots if r is not None]
        while stack:
            n, is_root = stack.pop()
            t = getattr(n, "type", None)
            if not isinstance(t, str):
                continue
            if not is_root:
                if t in ("FunctionExpression", "ArrowFunctionExpression", "FunctionDeclaration", "ClassBody"):
                    continue
                if t.endswith("Statement") or t in ("VariableDeclaration", "SwitchCase", "CatchClause"):
                    continue
            if t == "CallExpression":
                out.append(n)
            for k, v in vars(n).items():
                if k in ("range", "loc", "type"):
                    continue
                if isinstance(v, list):
                    stack.extend((x, False) for x in v if isinstance(getattr(x, "type", None), str))
                elif isinstance(getattr(v, "type", None), str):
                    stack.append((v, False))
        return out

    def _flatten(self, e, env, depth=0) -> List[Tuple[str, str]]:
        if depth > 8:
            return [("expr", self._text(e))]
        if e.type == "Literal" and isinstance(e.value, str):
            return [("lit", e.value)]
        if e.type == "TemplateLiteral":
            out = []
            for i, q in enumerate(e.quasis):
                if q.value.cooked:
                    out.append(("lit", q.value.cooked))
                if i < len(e.expressions):
                    out.append(("expr", self._text(e.expressions[i])))
            return out
        if e.type == "BinaryExpression" and e.operator == "+":
            return self._flatten(e.left, env, depth + 1) + self._flatten(e.right, env, depth + 1)
        if e.type == "Identifier":
            ds = self._defs.get(e.name, [])
            if ds:
                first = ds[0]
                init = getattr(first, "init", None)
                if init is not None and init.type in ("Literal", "TemplateLiteral", "BinaryExpression"):
                    out = self._flatten(init, env, depth + 1)
                    for d in ds[1:]:
                        ex = getattr(d, "expression", None)
                        if ex is not None and ex.type == "AssignmentExpression" and ex.operator == "+=":
                            out += self._flatten(ex.right, env, depth + 1)
                        else:
                            return [("expr", e.name)]
                    return out
        return [("expr", self._text(e))]

    def _text(self, e) -> str:
        return self.source[e.range[0]:e.range[1]]

    def _slice(self, sql, call, fn) -> str:
        names = set(re.findall(r"[A-Za-z_$][\w$]*", self._text(sql)))
        lines = set(range(call.loc.start.line, call.loc.end.line + 1))
        seen = set()
        frontier = list(names)
        while frontier:
            v = frontier.pop()
            if v in seen:
                continue
            seen.add(v)
            for d in self._defs.get(v, []):
                if d.loc.start.line <= call.loc.start.line:
                    lines.update(range(d.loc.start.line, d.loc.end.line + 1))
                    frontier += re.findall(r"[A-Za-z_$][\w$]*", self.source[d.range[0]:d.range[1]])
        start = fn.loc.start.line if fn is not None else 1
        for ln in range(start, call.loc.start.line):
            txt = self.lines[ln - 1]
            if re.search(r"\b(if|switch|while)\s*\(", txt) and set(re.findall(r"[A-Za-z_$][\w$]*", txt)) & seen:
                lines.add(ln)
                if ln < len(self.lines):
                    lines.add(ln + 1)
        out = []
        if fn is not None:
            out.append(self.lines[fn.loc.start.line - 1].strip())
        for ln in sorted(lines)[-40:]:
            out.append(self.lines[ln - 1].strip())
        return "\n".join(out)

    # ------------------------------------------------------------ fixer
    def make_fix(self, site: SinkSite) -> Optional[Fix]:
        call, sql, parts = site._call, site._sql, site._parts
        if not site.dynamic or site.taint < TAINT_UNKNOWN or site.has_params:
            return None
        if not any(k == "lit" and t.strip() for k, t in parts):
            return None
        style = self.paramstyle
        callee_chain = _member_chain(call.callee)
        is_sequelize = callee_chain[:1] == ["sequelize"] or "sequelize" in callee_chain
        if is_sequelize or call.callee.property.name.endswith("Raw") or callee_chain[-1:] == ["raw"]:
            style = "qmark"
        ph = (lambda i: f"${i}") if style == "dollar" else (lambda i: "?")
        res = parameterize(parts, ph, _js_concat)
        if res is None or res.in_lists:
            return None
        chunks = res.template.split("<IDENT>")
        if res.identifiers:
            body = ""
            for i, ch in enumerate(chunks):
                body += ch.replace("\\", "\\\\").replace("`", "\\`").replace("${", "\\${")
                if i < len(res.identifiers):
                    body += "${" + res.identifiers[i] + "}"
            new_sql = "`" + body + "`"
        else:
            new_sql = "'" + res.template.replace("\\", "\\\\").replace("'", "\\'").replace("\n", "\\n") + "'"
        params = "[" + ", ".join(res.params) + "]"
        edits = []   # (start, end, text) char offsets
        if sql.type == "Identifier":
            ds = site._defs.get(sql.name, [])
            if not ds or getattr(ds[0], "init", None) is None:
                return None
            edits.append((ds[0].init.range[0], ds[0].init.range[1], new_sql))
            for d in ds[1:]:
                stmt = self._enclosing_line_span(d)
                edits.append((stmt[0], stmt[1], ""))
            sql_text = sql.name
            anchor = ds[0]
        else:
            edits.append((sql.range[0], sql.range[1], new_sql))
            sql_text = None
            anchor = site._stmt
        if res.params:
            second = call.arguments[1] if len(call.arguments) > 1 else None
            if is_sequelize:
                if second is not None and second.type == "ObjectExpression":
                    edits.append((second.range[0] + 1, second.range[0] + 1, f" replacements: {params},"))
                else:
                    edits.append((sql.range[1], sql.range[1], f", {{ replacements: {params} }}"))
            else:
                edits.append((sql.range[1], sql.range[1], f", {params}"))
        if res.identifiers:
            line_start = self.source.rfind("\n", 0, anchor.range[0]) + 1
            indent = re.match(r"[ \t]*", self.source[line_start:]).group(0)
            guard = "".join(f"{indent}if (!/^[A-Za-z_][A-Za-z0-9_]*$/.test(String({x}))) {{ throw new Error('invalid SQL identifier'); }}\n"
                            for x in dict.fromkeys(res.identifiers))
            edits.append((line_start, line_start, guard))
        new_src = self.source
        for a, b, txt in sorted(edits, key=lambda x: x[0], reverse=True):
            new_src = new_src[:a] + txt + new_src[b:]
        first_line = min(self.source.count("\n", 0, a) + 1 for a, _, _ in edits)
        last_line = site._stmt.loc.end.line
        old_n = len(self.source.splitlines())
        new_lines = new_src.splitlines()
        delta = len(new_lines) - old_n
        repl = "\n".join(new_lines[first_line - 1:last_line + delta])
        expl = []
        if res.params:
            expl.append(f"Rewrote the query with {len(res.params)} bound parameter(s) "
                        f"({'$n' if style == 'dollar' else '?'} placeholders).")
        if res.identifiers:
            expl.append("Identifiers cannot be bound; added a strict identifier pattern check.")
        return Fix(first_line, last_line, repl, " ".join(expl), "parameterize" if res.params else "allowlist")

    def _enclosing_line_span(self, node):
        a = self.source.rfind("\n", 0, node.range[0]) + 1
        b = self.source.find("\n", node.range[1])
        return a, (b + 1 if b != -1 else len(self.source))


def _js_concat(pieces) -> str:
    out = []
    for k, t in pieces:
        out.append("'" + t.replace("\\", "\\\\").replace("'", "\\'") + "'" if k == "lit" else t)
    return " + ".join(out)


def analyze_source(source: str, filename: str = "<string>") -> List[SinkSite]:
    return JSAnalyzer(source, filename).analyze()
