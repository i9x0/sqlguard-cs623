"""AST-based SQL-injection analyzer for Python.

Intra-procedural, flow-sensitive taint tracking (strong updates in straight-line
code, weak updates inside branches/loops) with one level of function summaries
for helpers defined in the same module.
"""
from __future__ import annotations

import ast
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Set, Tuple

from ..models import (SinkSite, TAINT_NONE, TAINT_SANITIZED, TAINT_UNKNOWN, TAINT_PARAM,
                      TAINT_SOURCE, static_score_for, rule_id_for, message_for)

# ---------------------------------------------------------------- vocabulary
SINK_METHODS = {"execute", "executemany", "executescript", "raw", "extra", "read_sql",
                "read_sql_query", "exec_driver_sql", "query", "fetch", "fetchrow",
                "fetchval", "mogrify"}
SINK_FUNCS = {"text", "read_sql", "read_sql_query", "RawSQL"}
STRICT_SINKS = {"query", "fetch", "fetchrow", "fetchval", "text", "mogrify"}  # need string evidence

SOURCE_ROOTS = {"request", "req"}
SOURCE_SELF_ATTRS = {"request", "get_argument", "get_query_argument", "get_body_argument",
                     "get_arguments", "get_cookie"}
SOURCE_FUNCS = {"input", "raw_input"}
SOURCE_MODULE_ATTRS = {("sys", "argv"), ("os", "environ"), ("os", "getenv")}

SANITIZERS = {"int", "float", "bool", "abs", "len", "round", "UUID", "uuid4", "Decimal",
              "isdigit", "isnumeric", "hash", "ord"}
ESCAPERS = {"escape_string", "escape", "quote", "literal", "escape_sql", "addslashes",
            "real_escape_string"}
PASSTHROUGH_METHODS = {"strip", "lstrip", "rstrip", "lower", "upper", "title", "capitalize",
                       "replace", "format", "join", "encode", "decode", "split", "get",
                       "getlist", "getvalue", "pop", "copy", "casefold", "zfill", "ljust",
                       "rjust", "center", "removeprefix", "removesuffix", "__str__"}


@dataclass
class TaintVal:
    taint: int = TAINT_NONE
    sources: Set[str] = field(default_factory=set)
    escaped: bool = False
    construction: str = "unknown"   # only meaningful for strings
    stringy: bool = False           # do we have evidence this is a string?

    def merge(self, o: "TaintVal") -> "TaintVal":
        return TaintVal(max(self.taint, o.taint), self.sources | o.sources,
                        self.escaped or o.escaped, _merge_cons(self.construction, o.construction),
                        self.stringy or o.stringy)


_CONS_RANK = {"constant": 0, "parameterized": 0, "unknown": 1, "builder": 2, "percent": 3,
              "format": 3, "concat": 3, "fstring": 3, "template": 3}


def _merge_cons(a: str, b: str) -> str:
    return a if _CONS_RANK.get(a, 1) >= _CONS_RANK.get(b, 1) else b


CONST = TaintVal(TAINT_NONE, set(), False, "constant", True)


@dataclass
class VarDef:
    names: List[str]
    stmt: ast.stmt
    value: Optional[ast.AST]
    aug: bool = False


@dataclass
class FuncSummary:
    returns_param: bool = False
    ret: TaintVal = field(default_factory=TaintVal)


def _root_name(node: ast.AST) -> Optional[str]:
    while isinstance(node, (ast.Attribute, ast.Subscript, ast.Call)):
        node = node.func if isinstance(node, ast.Call) else node.value
    return node.id if isinstance(node, ast.Name) else None


def _attr_chain(node: ast.AST) -> List[str]:
    chain = []
    while True:
        if isinstance(node, ast.Attribute):
            chain.append(node.attr)
            node = node.value
        elif isinstance(node, ast.Call):
            node = node.func
        elif isinstance(node, ast.Subscript):
            node = node.value
        else:
            break
    if isinstance(node, ast.Name):
        chain.append(node.id)
    return list(reversed(chain))


def _call_name(call: ast.Call) -> str:
    f = call.func
    if isinstance(f, ast.Attribute):
        return f.attr
    if isinstance(f, ast.Name):
        return f.id
    return ""


class PythonAnalyzer:
    language = "python"

    def __init__(self, source: str, filename: str = "<string>"):
        self.source = source
        self.filename = filename
        self.lines = source.splitlines()
        self.tree = ast.parse(source)
        self.module_consts: Dict[str, TaintVal] = {}
        self.summaries: Dict[str, FuncSummary] = {}
        self.sites: List[SinkSite] = []
        self.paramstyle = self._detect_paramstyle()

    # ------------------------------------------------------------ public API
    def analyze(self) -> List[SinkSite]:
        self._collect_module_consts()
        funcs = [n for n in ast.walk(self.tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
        for _ in range(2):  # summaries for helper-of-helper chains
            for fn in funcs:
                self._analyze_function(fn, record=False)
        for fn in funcs:
            self._analyze_function(fn, record=True)
        # module-level code (scripts)
        mod_body = [s for s in self.tree.body if not isinstance(s, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))]
        self._analyze_body(None, mod_body, record=True)
        self.sites.sort(key=lambda s: (s.line, s.col))
        return self.sites

    # ------------------------------------------------------------ setup
    def _detect_paramstyle(self) -> str:
        mods = set()
        for n in ast.walk(self.tree):
            if isinstance(n, ast.Import):
                mods.update(a.name.split(".")[0] for a in n.names)
            elif isinstance(n, ast.ImportFrom) and n.module:
                mods.add(n.module.split(".")[0])
        if "asyncpg" in mods:
            return "dollar"
        if "sqlite3" in mods and not mods & {"psycopg2", "psycopg", "pymysql", "MySQLdb", "mysql", "aiopg", "aiomysql", "django"}:
            return "qmark"
        return "format"

    def _collect_module_consts(self):
        for st in self.tree.body:
            if isinstance(st, ast.Assign):
                v = self._eval(st.value, {}, set())
                for t in st.targets:
                    if isinstance(t, ast.Name):
                        self.module_consts[t.id] = v if v.taint == TAINT_NONE else TaintVal(TAINT_UNKNOWN)

    # ------------------------------------------------------------ functions
    def _analyze_function(self, fn, record: bool):
        env: Dict[str, TaintVal] = {}
        params = [a.arg for a in fn.args.posonlyargs + fn.args.args + fn.args.kwonlyargs]
        if fn.args.vararg:
            params.append(fn.args.vararg.arg)
        if fn.args.kwarg:
            params.append(fn.args.kwarg.arg)
        for p in params:
            if p in ("self", "cls"):
                continue
            if p in SOURCE_ROOTS:
                env[p] = TaintVal(TAINT_SOURCE, {p}, False, "unknown")
            else:
                env[p] = TaintVal(TAINT_PARAM, {p}, False, "unknown")
        self._cur_fn = fn
        self._returns: List[TaintVal] = []
        self._defs: Dict[str, List[VarDef]] = {}
        self._analyze_body(fn, fn.body, record, env)
        ret = TaintVal()
        for r in self._returns:
            ret = ret.merge(r)
        self.summaries[fn.name] = FuncSummary(returns_param=ret.taint >= TAINT_PARAM and
                                              any(s in params for s in ret.sources), ret=ret)

    def _analyze_body(self, fn, body, record, env=None):
        if env is None:
            env = {}
            self._cur_fn = None
            self._returns = []
            self._defs = {}
        self._block(body, env, weak=False, record=record)

    def _block(self, stmts, env, weak, record):
        for st in stmts:
            self._stmt(st, env, weak, record)

    def _assign(self, env, name, val: TaintVal, weak: bool):
        if weak and name in env:
            env[name] = env[name].merge(val)
        else:
            env[name] = val

    def _stmt(self, st, env, weak, record):
        if isinstance(st, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            return
        if record:
            self._find_sinks(st, env)
        if isinstance(st, (ast.Assign, ast.AnnAssign)):
            value = st.value
            targets = st.targets if isinstance(st, ast.Assign) else [st.target]
            if value is None:
                return
            val = self._eval(value, env, set())
            for t in targets:
                for name in self._target_names(t):
                    self._assign(env, name, val, weak)
                    self._defs.setdefault(name, []).append(VarDef([name], st, value))
                if isinstance(t, (ast.Attribute, ast.Subscript)):
                    root = _root_name(t)
                    if root and root in env:   # x[k] = tainted  -> x tainted (weak)
                        env[root] = env[root].merge(val)
        elif isinstance(st, ast.AugAssign):
            names = self._target_names(st.target)
            val = self._eval(st.value, env, set())
            for name in names:
                old = env.get(name, TaintVal(TAINT_UNKNOWN))
                merged = old.merge(val)
                if isinstance(st.op, ast.Add) and (old.stringy or val.stringy):
                    if old.construction == "constant" and val.construction == "constant":
                        merged.construction = "constant"
                    else:
                        merged.construction = "builder" if old.construction != "constant" else "concat"
                    merged.stringy = True
                env[name] = merged
                self._defs.setdefault(name, []).append(VarDef([name], st, st.value, aug=True))
        elif isinstance(st, ast.Expr):
            # list.append(tainted) / sb.write(tainted) -> container tainted
            c = st.value
            if isinstance(c, ast.Await):
                c = c.value
            if isinstance(c, ast.Call) and isinstance(c.func, ast.Attribute) and \
                    c.func.attr in ("append", "extend", "insert", "write", "add", "update"):
                root = _root_name(c.func.value)
                if root:
                    v = TaintVal()
                    for a in c.args:
                        v = v.merge(self._eval(a, env, set()))
                    if root in env:
                        env[root] = env[root].merge(v)
                    else:
                        env[root] = v
                    self._defs.setdefault(root, []).append(VarDef([root], st, None, aug=True))
        elif isinstance(st, ast.Return):
            if st.value is not None:
                self._returns.append(self._eval(st.value, env, set()))
        elif isinstance(st, ast.If):
            guarded = self._validation_guard(st)
            if guarded:
                for g in guarded:
                    if g in env and env[g].taint > TAINT_SANITIZED:
                        env[g] = TaintVal(TAINT_SANITIZED, set(env[g].sources), False, "unknown")
                return
            const = self._const_truth(st.test)
            if const is True:
                self._block(st.body, env, weak, record)
            elif const is False:
                self._block(st.orelse, env, weak, record)
            else:
                self._block(st.body, env, True, record)
                self._block(st.orelse, env, True, record)
        elif isinstance(st, (ast.For, ast.AsyncFor)):
            it = self._eval(st.iter, env, set())
            for name in self._target_names(st.target):
                self._assign(env, name, TaintVal(it.taint, set(it.sources), it.escaped, "unknown"), True)
            for _ in range(2):
                self._block(st.body, env, True, record and _ == 1)
            self._block(st.orelse, env, True, record)
        elif isinstance(st, ast.While):
            for _ in range(2):
                self._block(st.body, env, True, record and _ == 1)
            self._block(st.orelse, env, True, record)
        elif isinstance(st, (ast.With, ast.AsyncWith)):
            for item in st.items:
                if item.optional_vars is not None:
                    v = self._eval(item.context_expr, env, set())
                    for name in self._target_names(item.optional_vars):
                        self._assign(env, name, TaintVal(v.taint, set(v.sources), v.escaped, "unknown"), weak)
            self._block(st.body, env, weak, record)
        elif isinstance(st, ast.Try) or st.__class__.__name__ == "TryStar":
            self._block(st.body, env, weak, record)
            for h in st.handlers:
                self._block(h.body, env, True, record)
            self._block(st.orelse, env, True, record)
            self._block(st.finalbody, env, weak, record)
        elif st.__class__.__name__ == "Match":
            for case in st.cases:
                self._block(case.body, env, True, record)

    def _validation_guard(self, st: ast.If) -> List[str]:
        """Recognise `if not valid(x): raise/return` and `if x not in ALLOWED: raise/return`."""
        if st.orelse or not st.body or not all(isinstance(b, (ast.Raise, ast.Return, ast.Continue))
                                               or (isinstance(b, ast.Expr) and isinstance(b.value, ast.Call)
                                                   and _call_name(b.value) == "abort")
                                               for b in st.body):
            return []
        t = st.test
        if isinstance(t, ast.UnaryOp) and isinstance(t.op, ast.Not) and isinstance(t.operand, ast.Call):
            c = t.operand
            n = _call_name(c)
            if n in ("isidentifier", "isdigit", "isnumeric", "isalnum", "isalpha", "isdecimal"):
                inner = c.func.value
                if isinstance(inner, ast.Call) and _call_name(inner) == "str" and inner.args:
                    inner = inner.args[0]
                return [_root_name(inner)] if _root_name(inner) else []
            if n in ("fullmatch", "match") and len(c.args) >= 2:
                r = _root_name(c.args[1])
                return [r] if r else []
        if isinstance(t, ast.Compare) and len(t.ops) == 1 and isinstance(t.ops[0], ast.NotIn):
            r = _root_name(t.left)
            return [r] if r else []
        return []

    def _target_names(self, t) -> List[str]:
        if isinstance(t, ast.Name):
            return [t.id]
        if isinstance(t, (ast.Tuple, ast.List)):
            out = []
            for e in t.elts:
                out += self._target_names(e)
            return out
        if isinstance(t, ast.Starred):
            return self._target_names(t.value)
        return []

    def _const_truth(self, test) -> Optional[bool]:
        try:
            if isinstance(test, ast.Constant):
                return bool(test.value)
            names = {n.id for n in ast.walk(test) if isinstance(n, ast.Name)}
            if names:
                return None
            return bool(eval(compile(ast.Expression(test), "<c>", "eval"), {"__builtins__": {}}))
        except Exception:
            return None

    # ------------------------------------------------------------ expressions
    def _eval(self, node, env, seen) -> TaintVal:
        if node is None:
            return TaintVal()
        if isinstance(node, ast.Constant):
            return CONST if isinstance(node.value, str) else TaintVal(TAINT_NONE, set(), False, "constant")
        if isinstance(node, ast.JoinedStr):
            v = TaintVal(TAINT_NONE, set(), False, "constant", True)
            dyn = False
            for p in node.values:
                if isinstance(p, ast.FormattedValue):
                    dyn = True
                    v = v.merge(self._eval(p.value, env, seen))
            v.construction = "fstring" if dyn and v.taint > TAINT_NONE else "constant"
            v.stringy = True
            return v
        if isinstance(node, ast.Name):
            if node.id in env:
                return env[node.id]
            if node.id in self.module_consts:
                return self.module_consts[node.id]
            if node.id in SOURCE_ROOTS:
                return TaintVal(TAINT_SOURCE, {node.id})
            return TaintVal(TAINT_UNKNOWN, set(), False, "unknown")
        if isinstance(node, ast.BinOp):
            left = self._eval(node.left, env, seen)
            right = self._eval(node.right, env, seen)
            v = left.merge(right)
            if isinstance(node.op, ast.Mod) and (left.stringy or _is_str_const(node.left)):
                v.construction = "percent" if right.taint > TAINT_NONE else "constant"
                v.stringy = True
            elif isinstance(node.op, ast.Add) and (left.stringy or right.stringy):
                v.construction = "concat" if v.taint > TAINT_NONE else "constant"
                v.stringy = True
            return v
        if isinstance(node, ast.Call):
            return self._eval_call(node, env, seen)
        if isinstance(node, (ast.Attribute, ast.Subscript)):
            chain = _attr_chain(node)
            if self._is_source_chain(chain, env):
                return TaintVal(TAINT_SOURCE, {".".join(chain[:3])})
            base = node.value
            v = self._eval(base, env, seen)
            if isinstance(node, ast.Subscript):
                v = v.merge(self._eval(node.slice, env, seen)) if not isinstance(node.slice, ast.Constant) else v
            return TaintVal(max(v.taint, TAINT_UNKNOWN if v.taint == TAINT_NONE and not _is_const_tree(node) else v.taint),
                            set(v.sources), v.escaped, "unknown")
        if isinstance(node, ast.IfExp):
            c = self._const_truth(node.test)
            if c is True:
                return self._eval(node.body, env, seen)
            if c is False:
                return self._eval(node.orelse, env, seen)
            return self._eval(node.body, env, seen).merge(self._eval(node.orelse, env, seen))
        if isinstance(node, (ast.Tuple, ast.List, ast.Set)):
            v = TaintVal(TAINT_NONE, set(), False, "constant")
            for e in node.elts:
                v = v.merge(self._eval(e, env, seen))
            return v
        if isinstance(node, ast.Dict):
            v = TaintVal(TAINT_NONE, set(), False, "constant")
            for e in node.values:
                v = v.merge(self._eval(e, env, seen))
            return v
        if isinstance(node, ast.Await):
            return self._eval(node.value, env, seen)
        if isinstance(node, (ast.ListComp, ast.GeneratorExp, ast.SetComp)):
            v = TaintVal()
            for g in node.generators:
                v = v.merge(self._eval(g.iter, env, seen))
            return v
        if isinstance(node, ast.BoolOp):
            v = TaintVal()
            for e in node.values:
                v = v.merge(self._eval(e, env, seen))
            return v
        if isinstance(node, ast.Compare):
            return TaintVal(TAINT_NONE)
        if isinstance(node, ast.Starred):
            return self._eval(node.value, env, seen)
        return TaintVal(TAINT_UNKNOWN)

    def _is_source_chain(self, chain: List[str], env) -> bool:
        if not chain:
            return False
        if chain[0] in SOURCE_ROOTS and chain[0] not in env:
            return True
        if chain[0] in SOURCE_ROOTS and env.get(chain[0], TaintVal()).taint == TAINT_SOURCE:
            return True
        if chain[0] == "self" and len(chain) > 1 and chain[1] in SOURCE_SELF_ATTRS:
            return True
        if len(chain) >= 2 and (chain[0], chain[1]) in SOURCE_MODULE_ATTRS:
            return True
        return False

    def _eval_call(self, node: ast.Call, env, seen) -> TaintVal:
        name = _call_name(node)
        chain = _attr_chain(node.func)
        args = [self._eval(a, env, seen) for a in node.args] + \
               [self._eval(k.value, env, seen) for k in node.keywords]
        argv = TaintVal()
        for a in args:
            argv = argv.merge(a)
        if name in SOURCE_FUNCS and not isinstance(node.func, ast.Attribute):
            return TaintVal(TAINT_SOURCE, {name})
        if name in SANITIZERS:
            if argv.taint >= TAINT_UNKNOWN or (isinstance(node.func, ast.Attribute)):
                return TaintVal(TAINT_SANITIZED, set(argv.sources), False, "unknown")
            return TaintVal(TAINT_NONE)
        if name in ESCAPERS:
            v = TaintVal(argv.taint, set(argv.sources), True, "unknown", True)
            return v
        if isinstance(node.func, ast.Attribute):
            recv = self._eval(node.func.value, env, seen)
            if name == "format" and (recv.stringy or _is_str_const(node.func.value)):
                v = recv.merge(argv)
                v.construction = "format" if argv.taint > TAINT_NONE else "constant"
                v.stringy = True
                return v
            if name == "join":
                v = recv.merge(argv)
                v.construction = "builder" if argv.taint > TAINT_NONE else "constant"
                v.stringy = True
                return v
            if name == "replace" and recv.taint > TAINT_NONE:
                lits = [a.value for a in node.args if isinstance(a, ast.Constant)]
                v = TaintVal(recv.taint, set(recv.sources), recv.escaped, recv.construction, recv.stringy)
                if lits and isinstance(lits[0], str) and ("'" in lits[0] or '"' in lits[0]):
                    v.escaped = True
                return v
            if self._is_source_chain(chain, env):
                return TaintVal(TAINT_SOURCE, {".".join(chain[:3])}, recv.escaped, "unknown")
            if name in PASSTHROUGH_METHODS:
                v = recv.merge(argv) if name in ("get", "pop", "getlist") else recv
                return TaintVal(v.taint, set(v.sources), v.escaped, v.construction if name != "get" else "unknown",
                                v.stringy)
            # local helper (method) summary
            if name in self.summaries:
                return self._apply_summary(name, argv)
            if recv.taint > TAINT_NONE:
                return TaintVal(max(recv.taint, argv.taint), recv.sources | argv.sources, recv.escaped, "unknown")
        else:
            if name == "str":
                return argv
            if name in self.summaries:
                return self._apply_summary(name, argv)
            if name in ("text", "RawSQL", "SQL"):
                return argv
        # unknown function: result is unknown, but tainted args propagate
        t = max(argv.taint, TAINT_UNKNOWN)
        return TaintVal(t, set(argv.sources), argv.escaped, "unknown")

    def _apply_summary(self, name, argv: TaintVal) -> TaintVal:
        s = self.summaries[name]
        ret = s.ret
        if s.returns_param:
            t = max(argv.taint, ret.taint if ret.taint != TAINT_PARAM else TAINT_NONE)
            src = set(argv.sources)
            if ret.taint == TAINT_SOURCE:
                t, src = TAINT_SOURCE, src | ret.sources
            return TaintVal(t, src, ret.escaped or argv.escaped,
                            ret.construction if t > TAINT_NONE else "constant", ret.stringy)
        return TaintVal(ret.taint, set(ret.sources), ret.escaped, ret.construction, ret.stringy)

    # ------------------------------------------------------------ sinks
    def _find_sinks(self, st, env):
        for node in _walk_no_defs(st):
            if not isinstance(node, ast.Call):
                continue
            name = _call_name(node)
            is_method = isinstance(node.func, ast.Attribute)
            if not ((is_method and name in SINK_METHODS) or (not is_method and name in SINK_FUNCS)):
                continue
            sql_node = self._sql_arg(node, name)
            if sql_node is None:
                continue
            val = self._eval(sql_node, env, set())
            stringy = val.stringy or _is_str_const(sql_node)
            if name in STRICT_SINKS and not stringy:
                continue
            if not stringy and isinstance(sql_node, ast.Name) and sql_node.id not in env and \
                    sql_node.id not in self.module_consts:
                pass
            cons = val.construction if val.taint > TAINT_NONE or val.construction != "unknown" else "constant"
            if not stringy and cons == "unknown" and val.taint <= TAINT_UNKNOWN:
                # e.g. execute(some_object) -- nothing to say
                cons = "unknown"
            has_params = len(node.args) >= 2 or any(k.arg in ("params", "args", "parameters", "vars")
                                                    for k in node.keywords)
            if name == "extra":
                has_params = any(k.arg == "params" for k in node.keywords)
            if cons == "constant" and has_params:
                cons = "parameterized"
            if val.taint == TAINT_NONE and cons not in ("unknown",):
                cons = "parameterized" if has_params else "constant"
            ident = val.taint > TAINT_NONE and self._identifier_context(sql_node, env)
            site = SinkSite(
                file=self.filename, language="python",
                line=node.lineno, col=node.col_offset,
                end_line=getattr(node, "end_lineno", node.lineno),
                end_col=getattr(node, "end_col_offset", node.col_offset),
                sink=_sink_label(node), sql_expr=_seg(self.source, sql_node)[:300],
                construction=cons, taint=val.taint if cons != "constant" else TAINT_NONE,
                taint_sources=sorted(val.sources), escaped=val.escaped,
                identifier_context=ident, has_params=has_params)
            site.slice_code = self._slice(st, sql_node)
            site.static_score = static_score_for(site.construction, site.taint, ident, site.escaped)
            site.rule_id = rule_id_for("python", site.construction, ident)
            site.message = message_for(site)
            site._call = node          # kept for the fixer (not serialised)
            site._sql_node = sql_node
            site._stmt = st
            site._defs = {k: list(v) for k, v in self._defs.items()}
            site._fn = self._cur_fn
            self.sites.append(site)

    def _sql_arg(self, call: ast.Call, name: str):
        if name == "extra":
            for k in call.keywords:
                if k.arg in ("where", "select", "tables"):
                    return k.value.elts[0] if isinstance(k.value, (ast.List, ast.Tuple)) and k.value.elts else k.value
            return None
        if call.args:
            a = call.args[0]
            return a.args[0] if (isinstance(a, ast.Call) and _call_name(a) in ("text", "SQL") and a.args) else a
        for k in call.keywords:
            if k.arg in ("sql", "query", "statement", "operation", "raw_query"):
                return k.value
        return None

    def _identifier_context(self, sql_node, env) -> bool:
        from ..sqlfrag import parameterize
        parts = flatten_python(sql_node, self._defs)
        if not parts or all(k == "lit" for k, _ in parts):
            return False
        r = parameterize(parts, lambda i: "?", lambda p: "x")
        return bool(r and r.identifiers)

    def _slice(self, sink_stmt, sql_node) -> str:
        wanted = {n.id for n in ast.walk(sql_node) if isinstance(n, ast.Name)}
        lines: Set[int] = set()
        frontier = list(wanted)
        seen = set()
        while frontier:
            v = frontier.pop()
            if v in seen:
                continue
            seen.add(v)
            for d in self._defs.get(v, []):
                if d.stmt.lineno > sink_stmt.lineno:
                    continue
                for ln in range(d.stmt.lineno, getattr(d.stmt, "end_lineno", d.stmt.lineno) + 1):
                    lines.add(ln)
                if d.value is not None:
                    frontier += [n.id for n in ast.walk(d.value) if isinstance(n, ast.Name)]
        for ln in range(sink_stmt.lineno, getattr(sink_stmt, "end_lineno", sink_stmt.lineno) + 1):
            lines.add(ln)
        # control dependences: validation / branching on slice variables before the sink
        scope = self._cur_fn if self._cur_fn is not None else self.tree
        for node in ast.walk(scope):
            if isinstance(node, (ast.If, ast.While)) and node.lineno < sink_stmt.lineno:
                used = {n.id for n in ast.walk(node.test) if isinstance(n, ast.Name)}
                if used & seen:
                    lines.add(node.lineno)
                    if node.body:
                        b = node.body[0]
                        lines.update(range(b.lineno, getattr(b, "end_lineno", b.lineno) + 1))
        out = []
        fn = self._cur_fn
        if fn is not None:
            out.append(self.lines[fn.lineno - 1].strip())
        for ln in sorted(lines)[-40:]:
            out.append(self.lines[ln - 1].strip())
        return "\n".join(out)


# ---------------------------------------------------------------- helpers
def _walk_no_defs(node):
    stack = [node]
    while stack:
        n = stack.pop()
        yield n
        for c in ast.iter_child_nodes(n):
            if isinstance(c, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)):
                continue
            if isinstance(c, (ast.stmt, ast.excepthandler)) or c.__class__.__name__ == "match_case":
                continue   # nested statements are visited by the block walker
            stack.append(c)


def _is_str_const(n) -> bool:
    return isinstance(n, ast.Constant) and isinstance(n.value, str) or isinstance(n, ast.JoinedStr)


def _is_const_tree(n) -> bool:
    return all(not isinstance(x, (ast.Name, ast.Call)) for x in ast.walk(n))


def _seg(src, node) -> str:
    try:
        return ast.get_source_segment(src, node) or ""
    except Exception:
        return ""


def _sink_label(call: ast.Call) -> str:
    chain = _attr_chain(call.func)
    return ".".join(chain[-2:]) if chain else _call_name(call)


def flatten_python(node, defs: Dict[str, List[VarDef]] = None, depth: int = 0) -> List[Tuple[str, str]]:
    """Flatten a Python string-building expression into ("lit"|"expr", text) parts."""
    defs = defs or {}
    if depth > 6:
        return [("expr", ast.unparse(node))]
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return [("lit", node.value)]
    if isinstance(node, ast.JoinedStr):
        out = []
        for p in node.values:
            if isinstance(p, ast.Constant):
                out.append(("lit", p.value))
            elif isinstance(p, ast.FormattedValue):
                out.append(("expr", ast.unparse(p.value)))
        return out
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        return flatten_python(node.left, defs, depth + 1) + flatten_python(node.right, defs, depth + 1)
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod) and \
            isinstance(node.left, ast.Constant) and isinstance(node.left.value, str):
        return _flatten_percent(node.left.value, node.right)
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "format" \
            and isinstance(node.func.value, ast.Constant) and isinstance(node.func.value.value, str):
        return _flatten_format(node.func.value.value, node)
    if isinstance(node, ast.Name):
        ds = [d for d in defs.get(node.id, []) if d.value is not None]
        if not ds or not _is_string_building(ds[0].value):
            return [("expr", node.id)]
        if len(ds) == 1 and not ds[0].aug and ds[0].value is not None:
            return flatten_python(ds[0].value, defs, depth + 1)
        if ds and all(d.value is not None for d in ds) and not ds[0].aug and all(d.aug for d in ds[1:]):
            out = flatten_python(ds[0].value, defs, depth + 1)
            for d in ds[1:]:
                out += flatten_python(d.value, defs, depth + 1)
            return out
    return [("expr", ast.unparse(node))]


def _is_string_building(n) -> bool:
    if isinstance(n, ast.Constant):
        return isinstance(n.value, str)
    if isinstance(n, ast.JoinedStr):
        return True
    if isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Add, ast.Mod)):
        return _is_string_building(n.left) or _is_string_building(n.right)
    if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "format":
        return _is_string_building(n.func.value)
    return False


def _flatten_percent(fmt: str, right) -> List[Tuple[str, str]]:
    import re
    items = right.elts if isinstance(right, ast.Tuple) else [right]
    keyed = isinstance(right, ast.Dict)
    out, idx, pos = [], 0, 0
    for m in re.finditer(r"%(\([^)]*\))?[-#0 +]*\d*(?:\.\d+)?[sdifrxXeEgGc%]", fmt):
        out.append(("lit", fmt[pos:m.start()]))
        tok = m.group(0)
        if tok == "%%":
            out.append(("lit", "%"))
        elif m.group(1) and keyed:
            key = m.group(1)[1:-1]
            val = next((v for k, v in zip(right.keys, right.values)
                        if isinstance(k, ast.Constant) and k.value == key), None)
            out.append(("expr", ast.unparse(val) if val is not None else key))
        else:
            out.append(("expr", ast.unparse(items[idx]) if idx < len(items) else "?"))
            idx += 1
        pos = m.end()
    out.append(("lit", fmt[pos:]))
    return [p for p in out if p != ("lit", "")]


def _flatten_format(fmt: str, call: ast.Call) -> List[Tuple[str, str]]:
    import string
    out, auto = [], 0
    kw = {k.arg: k.value for k in call.keywords if k.arg}
    for lit, field_name, spec, conv in string.Formatter().parse(fmt):
        if lit:
            out.append(("lit", lit))
        if field_name is None:
            continue
        if field_name == "":
            node = call.args[auto] if auto < len(call.args) else None
            auto += 1
        elif field_name.isdigit():
            i = int(field_name)
            node = call.args[i] if i < len(call.args) else None
        else:
            base = field_name.split(".")[0].split("[")[0]
            node = kw.get(base)
        out.append(("expr", ast.unparse(node) if node is not None else field_name))
    return out


def analyze_source(source: str, filename: str = "<string>") -> List[SinkSite]:
    return PythonAnalyzer(source, filename).analyze()
