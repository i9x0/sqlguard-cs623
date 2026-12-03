"""Parser-based (javalang) SQL-injection analyzer for Java.

Flow-sensitive intra-procedural taint tracking with:
  * constant folding of branch conditions, ternaries and switch selectors,
  * abstract models of List / Map / array / StringBuilder contents,
  * per-parameter method summaries for helper methods in the same file
    (including inner classes),
  * servlet / Spring sources and JDBC / JdbcTemplate / JPA / Hibernate sinks.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Set, Tuple

import javalang
from javalang import tree as T

from ..models import (SinkSite, TAINT_NONE, TAINT_SANITIZED, TAINT_UNKNOWN, TAINT_PARAM,
                      TAINT_SOURCE, static_score_for, rule_id_for, message_for)
from ..sqlfrag import parameterize

SINKS = {"executeQuery", "executeUpdate", "execute", "addBatch", "executeLargeUpdate", "prepareStatement",
         "prepareCall", "nativeSQL", "query", "queryForList", "queryForObject", "queryForMap",
         "queryForRowSet", "queryForLong", "queryForInt", "update", "batchUpdate", "createQuery",
         "createNativeQuery", "createSQLQuery"}
STRICT = {"execute", "query", "update", "batchUpdate", "createQuery"}
SOURCE_TYPES = {"HttpServletRequest", "ServletRequest", "HttpServletRequestWrapper", "HttpSession"}
SOURCE_ANN = {"RequestParam", "PathVariable", "RequestBody", "RequestHeader", "CookieValue", "QueryParam",
              "PathParam", "FormParam", "HeaderParam", "ModelAttribute"}
SANITIZER_CALLS = {"parseInt", "parseLong", "parseDouble", "parseFloat", "parseBoolean", "fromString",
                   "encodeForSQL", "isDigits", "isNumeric"}
SANITIZER_VALUEOF_CLASSES = {"Integer", "Long", "Double", "Float", "Short", "Boolean", "Byte"}
SAFE_RETURNING = {"size", "length", "isEmpty", "equals", "equalsIgnoreCase", "contains", "hashCode",
                  "compareTo", "startsWith", "endsWith", "indexOf", "matches", "hasNext", "next" + "Int"}


@dataclass
class JVal:
    taint: int = TAINT_NONE
    sources: Set[str] = field(default_factory=set)
    escaped: bool = False
    construction: str = "unknown"
    stringy: bool = False
    const: object = None                  # python value if compile-time constant
    items: Optional[List["JVal"]] = None  # list / array model
    mapping: Optional[Dict[object, "JVal"]] = None  # map model
    is_source_obj: bool = False

    def merge(self, o: "JVal") -> "JVal":
        rank = {"constant": 0, "parameterized": 0, "unknown": 1, "builder": 2, "format": 3, "concat": 3}
        cons = self.construction if rank.get(self.construction, 1) >= rank.get(o.construction, 1) else o.construction
        return JVal(max(self.taint, o.taint), self.sources | o.sources, self.escaped or o.escaped, cons,
                    self.stringy or o.stringy, None, None, None, self.is_source_obj or o.is_source_obj)

    def copy(self) -> "JVal":
        return JVal(self.taint, set(self.sources), self.escaped, self.construction, self.stringy, self.const,
                    [i for i in self.items] if self.items is not None else None,
                    dict(self.mapping) if self.mapping is not None else None, self.is_source_obj)


def C(value=None, stringy=False) -> JVal:
    return JVal(TAINT_NONE, set(), False, "constant", stringy, value)


def _lit_value(v: str):
    if v.startswith('"'):
        try:
            return bytes(v[1:-1], "utf-8").decode("unicode_escape")
        except Exception:
            return v[1:-1]
    if v.startswith("'"):
        s = v[1:-1]
        return bytes(s, "utf-8").decode("unicode_escape") if s.startswith("\\") else s
    if v in ("true", "false"):
        return v == "true"
    if v == "null":
        return None
    try:
        t = v.rstrip("lLfFdD")
        if t.lower().startswith("0x"):
            return int(t, 16)
        return float(t) if any(ch in t for ch in ".eE") and not t.lower().startswith("0x") else int(t)
    except ValueError:
        return None


@dataclass
class Summary:
    flows: Set[int] = field(default_factory=set)   # parameter indices whose taint reaches the return
    ret: JVal = field(default_factory=JVal)


class JavaAnalyzer:
    language = "java"

    def __init__(self, source: str, filename: str = "<string>"):
        self.filename = filename
        self.wrapped = False
        self.source = source
        try:
            self.cu = javalang.parse.parse(source)
        except (javalang.parser.JavaSyntaxError, javalang.tokenizer.LexerError, TypeError, StopIteration):
            # bare method snippet: wrap in a class on the same line to keep line numbers
            self.cu = javalang.parse.parse("class __W { " + source + "\n}")
            self.wrapped = True
        self.lines = source.splitlines()
        self.fields: Dict[str, JVal] = {}
        self.summaries: Dict[str, Summary] = {}
        self.sites: List[SinkSite] = []

    # ------------------------------------------------------------ driver
    def analyze(self) -> List[SinkSite]:
        methods = []
        for _, node in self.cu.filter(T.ClassDeclaration):
            for f in node.fields:
                for d in f.declarators:
                    if d.initializer is not None and "final" in f.modifiers:
                        v = self._eval(d.initializer, {})
                        self.fields[d.name] = v if v.taint == TAINT_NONE else JVal(TAINT_UNKNOWN)
            methods += [m for m in node.methods] + list(node.constructors)
        for _ in range(2):
            for m in methods:
                self._method(m, record=False)
        for m in methods:
            self._method(m, record=True)
        uniq = {}
        for s in self.sites:
            uniq[(s.line, s.col, s.sink)] = s
        self.sites = sorted(uniq.values(), key=lambda s: (s.line, s.col))
        return self.sites

    def _method(self, m, record):
        env: Dict[str, JVal] = {}
        self._defs: Dict[str, List[int]] = {}
        self._inits: Dict[str, list] = {}
        self._returns: List[JVal] = []
        self._method_node = m
        ptypes = {_type_name(p.type) for p in m.parameters}
        is_servlet = bool(ptypes & SOURCE_TYPES) and bool(ptypes & {"HttpServletResponse", "ServletResponse"})
        for i, p in enumerate(m.parameters):
            tname = _type_name(p.type)
            anns = {a.name for a in (p.annotations or [])}
            if tname in SOURCE_TYPES:
                env[p.name] = JVal(TAINT_SOURCE, {p.name}, is_source_obj=True)
            elif anns & SOURCE_ANN:
                env[p.name] = JVal(TAINT_SOURCE, {f"@{p.name}"}, stringy=tname == "String")
            elif is_servlet:
                env[p.name] = JVal(TAINT_NONE)
            else:
                env[p.name] = JVal(TAINT_PARAM, {f"#{i}", p.name}, stringy=tname == "String")
        self._block(m.body or [], env, weak=False, record=record)
        ret = JVal()
        for r in self._returns:
            ret = ret.merge(r)
        flows = {int(s[1:]) for s in ret.sources if s.startswith("#")}
        self.summaries[m.name] = Summary(flows, ret)

    # ------------------------------------------------------------ statements
    def _assign(self, env, name, val: JVal, weak):
        if weak and name in env:
            env[name] = env[name].merge(val)
        else:
            env[name] = val

    def _block(self, stmts, env, weak, record):
        for st in stmts or []:
            self._stmt(st, env, weak, record)

    def _stmt(self, st, env, weak, record):
        if st is None:
            return
        if record:
            self._find_sinks(st, env)
        if isinstance(st, (T.LocalVariableDeclaration, T.VariableDeclaration)):
            for d in st.declarators:
                if d.initializer is not None:
                    v = self._eval(d.initializer, env)
                    self._assign(env, d.name, v, weak)
                    self._defs.setdefault(d.name, []).append(self._line_of(st))
                    self._inits.setdefault(d.name, []).append(("=", d.initializer, weak))
                else:
                    env.setdefault(d.name, C())
        elif isinstance(st, T.StatementExpression):
            self._expr_stmt(st.expression, env, weak, self._line_of(st))
        elif isinstance(st, T.IfStatement):
            c = self._const(st.condition, env)
            guarded = self._guard(st, env)
            if guarded:
                for g in guarded:
                    if g in env and env[g].taint > TAINT_SANITIZED:
                        env[g] = JVal(TAINT_SANITIZED, set(env[g].sources), stringy=env[g].stringy)
                return
            if c is True:
                self._stmt(st.then_statement, env, weak, record)
            elif c is False:
                self._stmt(st.else_statement, env, weak, record)
            else:
                self._stmt(st.then_statement, env, True, record)
                self._stmt(st.else_statement, env, True, record)
        elif isinstance(st, T.BlockStatement):
            self._block(st.statements, env, weak, record)
        elif isinstance(st, T.SwitchStatement):
            sel = self._const(st.expression, env)
            cases = st.cases or []
            if sel is not None:
                # find matching case, fall through until break
                start = None
                for i, cs in enumerate(cases):
                    labels = [self._const(e, env) for e in (cs.case or [])]
                    if sel in labels or (isinstance(sel, str) and len(sel) == 1 and ord(sel) in labels):
                        start = i
                        break
                if start is None:
                    start = next((i for i, cs in enumerate(cases) if not cs.case), None)
                if start is not None:
                    for cs in cases[start:]:
                        brk = False
                        for s2 in cs.statements:
                            if isinstance(s2, T.BreakStatement):
                                brk = True
                                break
                            self._stmt(s2, env, weak, record)
                        if brk:
                            break
                    return
            for cs in cases:
                self._block([s for s in cs.statements if not isinstance(s, T.BreakStatement)], env, True, record)
        elif isinstance(st, (T.ForStatement, T.WhileStatement, T.DoStatement)):
            ctrl = getattr(st, "control", None)
            if isinstance(ctrl, T.EnhancedForControl):
                it = self._eval(ctrl.iterable, env)
                elem = it.copy()
                if it.items is not None:
                    elem = JVal()
                    for x in it.items:
                        elem = elem.merge(x)
                elem.items, elem.mapping = None, None
                for d in ctrl.var.declarators:
                    self._assign(env, d.name, elem, True)
            elif isinstance(ctrl, T.ForControl) and ctrl.init is not None:
                inits = ctrl.init if isinstance(ctrl.init, list) else [ctrl.init]
                for ini in inits:
                    if isinstance(ini, T.VariableDeclaration):
                        self._stmt(ini, env, True, record)
            for i in range(2):
                self._stmt(st.body, env, True, record and i == 1)
        elif isinstance(st, T.TryStatement):
            for r in st.resources or []:
                v = self._eval(r.value, env)
                self._assign(env, r.name, v, weak)
                self._defs.setdefault(r.name, []).append(self._line_of(r))
            self._block(st.block, env, weak, record)
            for c in st.catches or []:
                self._block(c.block, env, True, record)
            self._block(st.finally_block, env, weak, record)
        elif isinstance(st, T.ReturnStatement):
            if st.expression is not None:
                self._returns.append(self._eval(st.expression, env))
        elif isinstance(st, T.SynchronizedStatement):
            self._block(st.block, env, weak, record)

    def _expr_stmt(self, e, env, weak, line):
        if isinstance(e, T.Assignment):
            tgt = e.expressionl
            name = self._ref_name(tgt)
            v = self._eval(e.value, env)
            if name is None:
                return
            if isinstance(tgt, T.MemberReference) and tgt.selectors:   # arr[i] = v
                if name in env:
                    env[name] = env[name].merge(v)
                return
            self._inits.setdefault(name, []).append((e.type, e.value, weak))
            if e.type == "=":
                self._assign(env, name, v, weak)
            elif e.type == "+=":
                old = env.get(name, JVal(TAINT_UNKNOWN))
                nv = old.merge(v)
                nv.stringy = old.stringy or v.stringy
                if nv.stringy:
                    nv.construction = "constant" if (old.construction == "constant" and v.construction == "constant") else "builder"
                    if old.const is not None and v.const is not None:
                        nv.const = str(old.const) + str(v.const)
                env[name] = nv
            else:
                env[name] = env.get(name, JVal()).merge(v)
            self._defs.setdefault(name, []).append(line)
        elif isinstance(e, T.MethodInvocation):
            # mutations of containers / builders used as statements
            self._eval(e, env, mutate=True, line=line)

    def _guard(self, st: T.IfStatement, env) -> List[str]:
        """`if (!allowed.contains(x)) throw/return` or `if (!x.matches(re)) throw` -> x validated."""
        then = st.then_statement
        body = then.statements if isinstance(then, T.BlockStatement) else [then]
        if st.else_statement is not None or not body or not all(
                isinstance(b, (T.ThrowStatement, T.ReturnStatement)) for b in body):
            return []
        c = st.condition
        if isinstance(c, T.MethodInvocation) and "!" in (c.prefix_operators or []):
            if c.member in ("contains", "containsKey") and c.arguments:
                n = self._ref_name(c.arguments[0])
                return [n] if n else []
            if c.member in ("matches",) and c.qualifier:
                return [c.qualifier.split(".")[0]]
            if c.member in ("isDigits", "isNumeric", "isAlphanumeric") and c.arguments:
                n = self._ref_name(c.arguments[0])
                return [n] if n else []
            if c.member in ("contains",) and c.selectors:
                pass
        # String.valueOf(x).matches(re) / x.trim().matches(re)
        if isinstance(c, T.MethodInvocation) and "!" in (c.prefix_operators or []) and c.selectors and                 isinstance(c.selectors[-1], T.MethodInvocation) and c.selectors[-1].member == "matches":
            if c.member == "valueOf" and c.arguments:
                n = self._ref_name(c.arguments[0])
                return [n] if n else []
            if c.qualifier:
                return [c.qualifier.split(".")[0]]
        # Arrays.asList(...).contains(x) appears as MethodInvocation with selectors
        if isinstance(c, T.MethodInvocation) and "!" in (c.prefix_operators or []) and c.selectors:
            last = c.selectors[-1]
            if isinstance(last, T.MethodInvocation) and last.member in ("contains", "containsKey") and last.arguments:
                n = self._ref_name(last.arguments[0])
                return [n] if n else []
        return []

    # ------------------------------------------------------------ expressions
    def _ref_name(self, e) -> Optional[str]:
        if isinstance(e, T.MemberReference):
            if e.qualifier in (None, "", "this"):
                return e.member
            return e.qualifier.split(".")[0]
        return None

    def _eval(self, e, env, mutate=False, line=0) -> JVal:
        v = self._eval_base(e, env, mutate, line)
        sels = getattr(e, "selectors", None) or []
        for sel in sels:
            v = self._apply_selector(v, sel, env, mutate, line, base_expr=e)
        if sels and isinstance(e, T.MethodInvocation) and e.member == "append" and e.qualifier in env \
                and all(isinstance(s, T.MethodInvocation) and s.member == "append" for s in sels):
            env[e.qualifier] = v          # sb.append(a).append(b) mutates sb
            self._defs.setdefault(e.qualifier, []).append(line)
        if v.const is not None and "!" in (getattr(e, "prefix_operators", None) or []):
            v = C(not v.const)
        if v.const is not None and "-" in (getattr(e, "prefix_operators", None) or []):
            try:
                v = C(-v.const)
            except TypeError:
                pass
        return v

    def _eval_base(self, e, env, mutate, line) -> JVal:
        if e is None:
            return JVal()
        if isinstance(e, T.Literal):
            val = _lit_value(e.value)
            return C(val, stringy=e.value.startswith('"'))
        if isinstance(e, T.MemberReference):
            if e.qualifier and e.qualifier not in ("this",):
                root = e.qualifier.split(".")[0]
                if root in env:
                    base = env[root]
                    return JVal(base.taint, set(base.sources), base.escaped, "unknown", False)
                return self.fields.get(e.member, JVal(TAINT_UNKNOWN))
            if e.member in env:
                return env[e.member]
            if e.member in self.fields:
                return self.fields[e.member]
            return JVal(TAINT_UNKNOWN)
        if isinstance(e, T.BinaryOperation):
            l = self._eval(e.operandl, env)
            r = self._eval(e.operandr, env)
            out = l.merge(r)
            if e.operator == "+" and (l.stringy or r.stringy):
                out.stringy = True
                out.construction = "concat" if out.taint > TAINT_NONE else "constant"
                if l.const is not None and r.const is not None:
                    out.const = _jstr(l.const) + _jstr(r.const)
            else:
                out.stringy = False
                cv = _binop(e.operator, l.const, r.const)
                if cv is not None:
                    return C(cv)
                if e.operator in ("==", "!=", "<", ">", "<=", ">=", "&&", "||", "instanceof"):
                    return C(None)
                if out.taint >= TAINT_PARAM:   # arithmetic on tainted -> numeric (sanitized)
                    out.taint = TAINT_SANITIZED
            return out
        if isinstance(e, T.TernaryExpression):
            c = self._const(e.condition, env)
            if c is True:
                return self._eval(e.if_true, env)
            if c is False:
                return self._eval(e.if_false, env)
            return self._eval(e.if_true, env).merge(self._eval(e.if_false, env))
        if isinstance(e, T.Cast):
            return self._eval(e.expression, env)
        if isinstance(e, T.MethodInvocation):
            return self._invoke(e, env, mutate, line)
        if isinstance(e, T.ClassCreator):
            tname = _type_name(e.type)
            args = [self._eval(a, env) for a in e.arguments or []]
            av = JVal()
            for a in args:
                av = av.merge(a)
            if tname in ("ArrayList", "LinkedList", "Vector", "Stack", "HashSet", "LinkedHashSet"):
                items = list(args[0].items) if args and args[0].items is not None else []
                return JVal(av.taint, av.sources, items=items)
            if tname in ("HashMap", "LinkedHashMap", "TreeMap", "Hashtable", "Properties"):
                return JVal(TAINT_NONE, mapping={})
            if tname in ("StringBuilder", "StringBuffer", "String"):
                out = av.copy() if args else C("", stringy=True)
                out.stringy = True
                out.items = out.mapping = None
                if tname != "String":
                    out.construction = "builder" if out.taint > TAINT_NONE else "constant"
                return out
            if e.body is not None:
                return JVal(TAINT_NONE)
            return JVal(max(av.taint, TAINT_NONE), av.sources, av.escaped, "unknown")
        if isinstance(e, T.ArrayCreator):
            init = e.initializer
            items = [self._eval(x, env) for x in (init.initializers if init else [])]
            return JVal(max([i.taint for i in items], default=TAINT_NONE),
                        set().union(*[i.sources for i in items]) if items else set(), items=items)
        if isinstance(e, T.ArrayInitializer):
            items = [self._eval(x, env) for x in e.initializers or []]
            return JVal(max([i.taint for i in items], default=TAINT_NONE), items=items)
        if isinstance(e, T.Assignment):
            self._expr_stmt(e, env, False, line)
            return self._eval(e.value, env)
        if isinstance(e, T.LambdaExpression) or isinstance(e, T.MethodReference):
            return JVal(TAINT_NONE)
        if isinstance(e, T.This):
            return JVal(TAINT_UNKNOWN)
        if isinstance(e, T.ClassReference):
            return C()
        return JVal(TAINT_UNKNOWN)

    def _apply_selector(self, recv: JVal, sel, env, mutate, line, base_expr=None) -> JVal:
        if isinstance(sel, T.ArraySelector):
            idx = self._const(sel.index, env)
            if recv.items is not None:
                if isinstance(idx, int) and 0 <= idx < len(recv.items):
                    return recv.items[idx]
                out = JVal()
                for it in recv.items:
                    out = out.merge(it)
                return out
            return JVal(recv.taint, set(recv.sources), recv.escaped, "unknown", recv.stringy)
        if isinstance(sel, T.MethodInvocation):
            return self._method_on(recv, sel.member, sel.arguments or [], env, None, mutate, line)
        if isinstance(sel, T.MemberReference):
            return JVal(recv.taint, set(recv.sources), recv.escaped, "unknown")
        return recv

    def _invoke(self, e: T.MethodInvocation, env, mutate, line) -> JVal:
        q = e.qualifier or ""
        root = q.split(".")[0] if q else ""
        args = e.arguments or []
        if q == "" or q == "this":
            # local / helper method
            if e.member in self.summaries:
                return self._apply_summary(e.member, args, env)
            av = JVal()
            for a in args:
                av = av.merge(self._eval(a, env))
            return JVal(max(av.taint, TAINT_UNKNOWN), av.sources, av.escaped, "unknown", av.stringy)
        if root in env:
            recv = env[root]
            if "." in q:
                recv = JVal(recv.taint, set(recv.sources), recv.escaped, "unknown", is_source_obj=recv.is_source_obj)
            return self._method_on(recv, e.member, args, env, root if "." not in q else None, mutate, line)
        # static call: Class.method(...)
        cls = q.split(".")[-1]
        avs = [self._eval(a, env) for a in args]
        av = JVal()
        for a in avs:
            av = av.merge(a)
        if e.member in SANITIZER_CALLS or (e.member == "valueOf" and cls in SANITIZER_VALUEOF_CLASSES):
            return JVal(TAINT_SANITIZED if av.taint > TAINT_NONE else TAINT_NONE, av.sources)
        if cls == "String" and e.member == "format":
            out = av.copy()
            out.items = out.mapping = None
            out.stringy = True
            out.construction = "format" if any(a.taint > TAINT_NONE for a in avs[1:]) else "constant"
            out.taint = max([a.taint for a in avs[1:]], default=TAINT_NONE)
            return out
        if cls == "String" and e.member in ("valueOf", "join", "copyValueOf"):
            out = av.copy()
            out.items = out.mapping = None
            out.stringy = True
            out.construction = "builder" if e.member == "join" and out.taint else out.construction
            return out
        if cls in ("Arrays", "List", "Set", "Stream") and e.member in ("asList", "of"):
            return JVal(av.taint, av.sources, items=avs)
        if e.member in self.summaries and cls not in ("Math",):
            return self._apply_summary(e.member, args, env)
        if cls == "Math":
            return JVal(TAINT_SANITIZED if av.taint else TAINT_NONE)
        escaped = e.member.lower().startswith("escape") and "sql" in e.member.lower()
        return JVal(av.taint, av.sources, av.escaped or escaped, "unknown", av.stringy)

    def _method_on(self, recv: JVal, member: str, args, env, recv_name, mutate, line) -> JVal:
        avs = [self._eval(a, env) for a in args]
        av = JVal()
        for a in avs:
            av = av.merge(a)
        # ---- sources
        if recv.is_source_obj:
            if member in ("getSession", "getServletContext", "getRequestDispatcher", "setAttribute",
                          "setCharacterEncoding"):
                return JVal(TAINT_NONE)
            return JVal(TAINT_SOURCE, set(recv.sources) | {f"request.{member}"}, stringy=member in (
                "getParameter", "getHeader", "getQueryString", "getRequestURI", "getPathInfo", "getValue"),
                is_source_obj=member in ("getCookies", "getParameterMap", "getHeaders", "getParameterNames",
                                         "getParameterValues", "getReader", "getInputStream", "getHeaderNames"))
        # ---- container models
        if recv.items is not None and member in ("add", "addLast", "push", "offer", "addAll", "remove", "get",
                                                 "set", "getFirst", "getLast", "peek", "pop", "poll",
                                                 "iterator", "toArray", "stream", "next", "clear"):
            items = recv.items
            out = None
            if member in ("add", "addLast", "push", "offer"):
                if len(avs) == 2:
                    idx = self._const(args[0], env)
                    if isinstance(idx, int) and 0 <= idx <= len(items):
                        items.insert(idx, avs[1])
                    else:
                        items.append(avs[1])
                elif avs:
                    if member == "push":
                        items.insert(0, avs[0])
                    else:
                        items.append(avs[0])
                out = C(True)
            elif member == "addAll" and avs:
                items.extend(avs[0].items or [avs[0]])
                out = C(True)
            elif member == "remove" and avs:
                idx = self._const(args[0], env)
                if isinstance(idx, int) and not isinstance(idx, bool) and 0 <= idx < len(items):
                    out = items.pop(idx)
                else:
                    out = C(None)
            elif member in ("get",) and avs:
                idx = self._const(args[0], env)
                if isinstance(idx, int) and 0 <= idx < len(items):
                    out = items[idx]
            elif member in ("getFirst", "peek", "pop", "poll") and items:
                out = items[0] if member in ("getFirst", "peek") else items.pop(0)
            elif member == "getLast" and items:
                out = items[-1]
            elif member == "clear":
                items.clear()
                out = C()
            elif member == "set" and len(avs) == 2:
                idx = self._const(args[0], env)
                if isinstance(idx, int) and 0 <= idx < len(items):
                    out = items[idx]
                    items[idx] = avs[1]
            if out is None:
                out = JVal()
                for it in items:
                    out = out.merge(it)
                if member in ("iterator", "toArray", "stream"):
                    return JVal(out.taint, out.sources, items=list(items))
            if recv_name and recv_name in env:
                env[recv_name] = JVal(max([i.taint for i in items], default=TAINT_NONE),
                                      set().union(*[i.sources for i in items]) if items else set(),
                                      items=items)
            return out
        if recv.mapping is not None and member in ("put", "get", "getOrDefault", "remove", "putIfAbsent",
                                                   "values", "keySet", "entrySet", "containsKey"):
            mp = recv.mapping
            if member in ("put", "putIfAbsent") and len(avs) == 2:
                k = self._const(args[0], env)
                if k is None:
                    k = ("?", len(mp))
                if member == "put" or k not in mp:
                    mp[k] = avs[1]
                if recv_name and recv_name in env:
                    allv = JVal()
                    for x in mp.values():
                        allv = allv.merge(x)
                    env[recv_name] = JVal(allv.taint, allv.sources, mapping=mp)
                return C()
            if member in ("get", "getOrDefault", "remove") and avs:
                k = self._const(args[0], env)
                if k is not None and k in mp:
                    return mp[k] if member != "remove" else mp.pop(k)
                if k is not None and not any(isinstance(x, tuple) for x in mp):
                    return avs[1] if member == "getOrDefault" and len(avs) > 1 else C(None)
            if member == "containsKey":
                return C(None)
            allv = JVal()
            for x in mp.values():
                allv = allv.merge(x)
            return JVal(allv.taint, allv.sources, allv.escaped, "unknown")
        # ---- builders
        if member in ("append", "insert", "replace", "concat") and (recv.stringy or recv.construction == "builder"):
            nv = recv.merge(av if member != "insert" else (avs[-1] if avs else JVal()))
            nv.stringy = True
            if member in ("append", "insert", "concat"):
                nv.construction = "builder" if nv.taint > TAINT_NONE else "constant"
                if recv.const is not None and avs and avs[-1].const is not None and member != "insert":
                    nv.const = _jstr(recv.const) + _jstr(avs[-1].const)
            if member == "replace" and len(args) == 2 and recv.taint:
                a0 = self._const(args[0], env)
                if isinstance(a0, str) and "'" in a0:
                    nv.escaped = True
                nv.taint = recv.taint
                nv.construction = recv.construction
            if recv_name and member != "concat" and member != "replace":
                env[recv_name] = nv
                self._defs.setdefault(recv_name, []).append(line)
            return nv
        if member in ("toString", "trim", "strip", "toLowerCase", "toUpperCase", "intern", "substring",
                      "replaceAll", "replaceFirst", "getBytes", "toCharArray", "split", "getValue",
                      "getName", "nextElement", "next", "orElse", "get", "decode", "encode", "encodeToString",
                      "getKey"):
            out = recv.copy()
            if member in ("split", "toCharArray"):
                out.items = None
            if out.const is not None and member == "substring":
                try:
                    a = [self._const(x, env) for x in args]
                    out.const = out.const[a[0]:a[1]] if len(a) == 2 else out.const[a[0]:]
                except Exception:
                    out.const = None
            elif member not in ("toString", "trim", "intern"):
                out.const = None
            if member in ("replaceAll", "replaceFirst") and recv.taint:
                a0 = self._const(args[0], env) if args else None
                if isinstance(a0, str) and "'" in a0:
                    out.escaped = True
            if member == "orElse":
                out = out.merge(av)
            return out
        if recv.const is not None and isinstance(recv.const, str):
            cv = _string_method(recv.const, member, [self._const(a, env) for a in args])
            if cv is not None:
                return C(cv, stringy=isinstance(cv, str))
        if member in SAFE_RETURNING:
            return C(None)
        if member in SANITIZER_CALLS:
            return JVal(TAINT_SANITIZED if av.taint else TAINT_NONE)
        if member in self.summaries and recv.taint <= TAINT_UNKNOWN:
            return self._apply_summary(member, args, env)
        t = max(recv.taint if recv.taint != TAINT_UNKNOWN else TAINT_NONE, av.taint)
        if t == TAINT_NONE:
            t = TAINT_UNKNOWN if recv.taint == TAINT_UNKNOWN else TAINT_NONE
            if member.startswith(("get", "find", "read", "load", "fetch")):
                t = max(t, TAINT_UNKNOWN)
        return JVal(t, recv.sources | av.sources, recv.escaped or av.escaped, "unknown", recv.stringy)

    def _apply_summary(self, name, args, env) -> JVal:
        s = self.summaries[name]
        avs = [self._eval(a, env) for a in args]
        out = JVal(s.ret.taint if s.ret.taint in (TAINT_SOURCE, TAINT_UNKNOWN) else TAINT_NONE,
                   {x for x in s.ret.sources if not x.startswith("#")} if s.ret.taint == TAINT_SOURCE else set(),
                   s.ret.escaped, s.ret.construction, s.ret.stringy, s.ret.const if not s.flows else None)
        for i in s.flows:
            if i < len(avs):
                out = out.merge(avs[i])
                out.construction = s.ret.construction if s.ret.construction != "constant" else avs[i].construction
        if s.ret.taint == TAINT_SANITIZED and out.taint > TAINT_SANITIZED:
            out.taint = TAINT_SANITIZED
        return out

    # ------------------------------------------------------------ constants
    def _const(self, e, env):
        try:
            v = self._eval(e, env)
        except Exception:
            return None
        return v.const if v.taint == TAINT_NONE else None

    # ------------------------------------------------------------ sinks
    def _line_of(self, node) -> int:
        pos = getattr(node, "position", None)
        if pos:
            return pos.line if hasattr(pos, "line") else pos[0]
        best = None
        for _, n in node:
            p = getattr(n, "position", None)
            if p:
                ln = p.line if hasattr(p, "line") else p[0]
                best = ln if best is None else min(best, ln)
        return best or 0

    def _find_sinks(self, st, env):
        if isinstance(st, (T.IfStatement, T.BlockStatement, T.ForStatement, T.WhileStatement, T.DoStatement,
                           T.TryStatement, T.SwitchStatement, T.SynchronizedStatement)):
            exprs = []
            if isinstance(st, T.IfStatement):
                exprs = [st.condition]
            elif isinstance(st, (T.WhileStatement, T.DoStatement)):
                exprs = [st.condition]
            elif isinstance(st, T.SwitchStatement):
                exprs = [st.expression]
            elif isinstance(st, T.TryStatement):
                exprs = [r.value for r in st.resources or []]
            nodes = []
            for ex in exprs:
                if ex is not None:
                    nodes += [n for _, n in ex.filter(T.MethodInvocation)]
        else:
            nodes = [n for _, n in st.filter(T.MethodInvocation)]
            nodes = [n for n in nodes if not self._inside_lambda_or_class(st, n)]
        for inv in nodes:
            self._check_invocation(inv, st, env)
            for sel in inv.selectors or []:
                if isinstance(sel, T.MethodInvocation):
                    self._check_invocation(sel, st, env, parent=inv)

    def _inside_lambda_or_class(self, st, n) -> bool:
        for path, x in st.filter(T.LambdaExpression):
            if any(y is n for _, y in x.filter(T.MethodInvocation)):
                return True
        for path, x in st.filter(T.ClassCreator):
            if x.body and any(y is n for b in x.body for _, y in b.filter(T.MethodInvocation)):
                return True
        return False

    def _check_invocation(self, inv, st, env, parent=None):
        if inv.member not in SINKS or not inv.arguments:
            return
        sql = inv.arguments[0]
        val = self._eval(sql, env)
        if inv.member in STRICT and not val.stringy:
            return
        if inv.member in ("execute", "query", "update") and not val.stringy and val.taint < TAINT_PARAM:
            return
        line = self._line_of(inv) or self._line_of(st)
        if parent is not None:
            line = self._line_of(parent) or line
        cons = val.construction
        if val.taint == TAINT_NONE:
            cons = "constant"
        if cons == "constant" and (len(inv.arguments) > 1 or self._has_bind_after(st, inv)):
            cons = "parameterized"
        if cons == "unknown" and not val.stringy and val.taint <= TAINT_UNKNOWN:
            cons = "unknown"
        parts = self._flatten(sql, env)
        ident = False
        if val.taint > TAINT_NONE and parts and any(k == "expr" for k, _ in parts):
            r = parameterize(parts, lambda i: "?", lambda p: "x")
            ident = bool(r and r.identifiers)
        site = SinkSite(file=self.filename, language="java", line=line, col=0, end_line=line, end_col=0,
                        sink=f"{(inv.qualifier or '').split('.')[-1] or 'obj'}.{inv.member}",
                        sql_expr=self._expr_text(sql)[:300], construction=cons,
                        taint=val.taint if cons not in ("constant", "parameterized") else TAINT_NONE,
                        taint_sources=sorted(s for s in val.sources if not s.startswith("#")),
                        escaped=val.escaped, identifier_context=ident,
                        has_params=len(inv.arguments) > 1)
        site.slice_code = self._slice(sql, line)
        site.static_score = static_score_for(site.construction, site.taint, ident, site.escaped)
        site.rule_id = rule_id_for("java", site.construction, ident)
        site.message = message_for(site)
        site._parts = parts
        site._inv = inv
        site._stmt = st
        self.sites.append(site)

    def _has_bind_after(self, st, inv) -> bool:
        return inv.member in ("prepareStatement", "prepareCall", "createQuery", "createNativeQuery")

    def _flatten(self, e, env, depth=0) -> List[Tuple[str, str]]:
        if depth > 8:
            return [("expr", self._expr_text(e))]
        if isinstance(e, T.MemberReference) and not e.qualifier and not e.selectors:
            defs = self._inits.get(e.member, [])
            if defs and defs[0][0] == "=" and not any(w for _, _, w in defs) and                     all(op == "+=" for op, _, _ in defs[1:]) and _is_string_building(defs[0][1]):
                out = []
                for _, ex, _ in defs:
                    out += self._flatten(ex, env, depth + 1)
                return out
        if isinstance(e, T.Literal) and e.value.startswith('"') and not e.selectors:
            return [("lit", _lit_value(e.value))]
        if isinstance(e, T.BinaryOperation) and e.operator == "+":
            return self._flatten(e.operandl, env, depth + 1) + self._flatten(e.operandr, env, depth + 1)
        if isinstance(e, T.MethodInvocation) and e.qualifier == "String" and e.member == "format" and e.arguments \
                and isinstance(e.arguments[0], T.Literal):
            fmt = _lit_value(e.arguments[0].value)
            out, idx, pos = [], 1, 0
            for m in re.finditer(r"%[-#0 +,(]*\d*(?:\.\d+)?[sdfxXbcego%n]", fmt):
                out.append(("lit", fmt[pos:m.start()]))
                if m.group(0) == "%%":
                    out.append(("lit", "%"))
                elif m.group(0) == "%n":
                    out.append(("lit", "\n"))
                else:
                    out.append(("expr", self._expr_text(e.arguments[idx]) if idx < len(e.arguments) else "?"))
                    idx += 1
                pos = m.end()
            out.append(("lit", fmt[pos:]))
            return [p for p in out if p != ("lit", "")]
        return [("expr", self._expr_text(e))]

    # ------------------------------------------------------------ source text helpers
    def _expr_text(self, e) -> str:
        return _render(e)

    def _slice(self, sql_expr, sink_line) -> str:
        names = {n.member for _, n in sql_expr.filter(T.MemberReference)} | \
                {(n.qualifier or "").split(".")[0] for _, n in sql_expr.filter(T.MethodInvocation) if n.qualifier}
        lines = {sink_line}
        frontier = list(names)
        seen = set()
        while frontier:
            v = frontier.pop()
            if v in seen or not v:
                continue
            seen.add(v)
            for ln in self._defs.get(v, []):
                if 0 < ln <= sink_line:
                    lines.add(ln)
                    txt = self.lines[ln - 1] if ln - 1 < len(self.lines) else ""
                    frontier += re.findall(r"[A-Za-z_]\w*", txt.split("=", 1)[-1])
        ml0 = self._line_of(self._method_node) or 1
        for ln in range(ml0, sink_line):
            txt = self.lines[ln - 1] if ln - 1 < len(self.lines) else ""
            if re.search(r"\b(if|switch|while)\s*\(", txt) and set(re.findall(r"[A-Za-z_]\w*", txt)) & seen:
                lines.add(ln)
                if ln < len(self.lines):
                    lines.add(ln + 1)
        out = []
        m = self._method_node
        ml = self._line_of(m)
        if ml and ml - 1 < len(self.lines):
            out.append(self.lines[ml - 1].strip())
        for ln in sorted(lines)[-40:]:
            if 0 < ln <= len(self.lines):
                out.append(self.lines[ln - 1].strip())
        return "\n".join(out)


def _is_string_building(e) -> bool:
    if isinstance(e, T.Literal):
        return e.value.startswith('"')
    if isinstance(e, T.BinaryOperation) and e.operator == "+":
        return _is_string_building(e.operandl) or _is_string_building(e.operandr)
    if isinstance(e, T.MethodInvocation) and e.qualifier == "String" and e.member == "format":
        return True
    return False


def _type_name(t) -> str:
    while t is not None and getattr(t, "sub_type", None) is not None:
        t = t.sub_type
    return getattr(t, "name", "") if t is not None else ""


def _jstr(v) -> str:
    if v is True:
        return "true"
    if v is False:
        return "false"
    if v is None:
        return "null"
    return str(v)


def _binop(op, a, b):
    if a is None or b is None:
        return None
    try:
        if op == "+":
            return a + b if not (isinstance(a, str) or isinstance(b, str)) else None
        if op == "-":
            return a - b
        if op == "*":
            return a * b
        if op == "/":
            return a // b if isinstance(a, int) and isinstance(b, int) else a / b
        if op == "%":
            return a % b
        if op == ">":
            return a > b
        if op == "<":
            return a < b
        if op == ">=":
            return a >= b
        if op == "<=":
            return a <= b
        if op == "==":
            return a == b
        if op == "!=":
            return a != b
        if op == "&&":
            return bool(a) and bool(b)
        if op == "||":
            return bool(a) or bool(b)
    except Exception:
        return None
    return None


def _string_method(s: str, member: str, args):
    try:
        if member == "charAt":
            return s[args[0]]
        if member == "length":
            return len(s)
        if member == "equals":
            return s == args[0]
        if member == "equalsIgnoreCase":
            return s.lower() == str(args[0]).lower()
        if member == "isEmpty":
            return len(s) == 0
        if member == "contains":
            return args[0] in s
        if member == "startsWith":
            return s.startswith(args[0])
        if member == "toUpperCase":
            return s.upper()
        if member == "toLowerCase":
            return s.lower()
        if member == "hashCode":
            h = 0
            for ch in s:
                h = (31 * h + ord(ch)) & 0xFFFFFFFF
            return h - (1 << 32) if h >= (1 << 31) else h
    except Exception:
        return None
    return None


def _render(e) -> str:
    """Best-effort Java source rendering of an expression AST (for fixes / messages)."""
    if e is None:
        return ""
    pre = "".join(getattr(e, "prefix_operators", None) or [])
    post = "".join(getattr(e, "postfix_operators", None) or [])
    if isinstance(e, T.Literal):
        base = e.value
    elif isinstance(e, T.MemberReference):
        base = (e.qualifier + "." if e.qualifier else "") + e.member
    elif isinstance(e, T.MethodInvocation):
        base = (e.qualifier + "." if e.qualifier else "") + e.member + "(" + ", ".join(_render(a) for a in e.arguments or []) + ")"
    elif isinstance(e, T.BinaryOperation):
        base = _render(e.operandl) + " " + e.operator + " " + _render(e.operandr)
    elif isinstance(e, T.Cast):
        base = "(" + _type_name(e.type) + ") " + _render(e.expression)
    elif isinstance(e, T.ClassCreator):
        base = "new " + _type_name(e.type) + "(" + ", ".join(_render(a) for a in e.arguments or []) + ")"
    elif isinstance(e, T.TernaryExpression):
        base = "(" + _render(e.condition) + " ? " + _render(e.if_true) + " : " + _render(e.if_false) + ")"
    elif isinstance(e, T.This):
        base = "this"
    else:
        base = e.__class__.__name__
    for sel in getattr(e, "selectors", None) or []:
        if isinstance(sel, T.MethodInvocation):
            base += "." + sel.member + "(" + ", ".join(_render(a) for a in sel.arguments or []) + ")"
        elif isinstance(sel, T.ArraySelector):
            base += "[" + _render(sel.index) + "]"
        elif isinstance(sel, T.MemberReference):
            base += "." + sel.member
    return pre + base + post


def analyze_source(source: str, filename: str = "<string>") -> List[SinkSite]:
    return JavaAnalyzer(source, filename).analyze()
