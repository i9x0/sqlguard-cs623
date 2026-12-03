"""Generate the labelled synthetic code corpus (Python / Java / JavaScript).

Every sample is a small, realistic function that hands SQL to a database API.
label = 1 -> attacker-controlled data reaches the SQL text (CWE-89)
label = 0 -> safe (parameterized, constant, cast, allow-listed, ...)

Templates are grouped into *families*; a set of families is held out entirely
for the "unseen-pattern" generalisation test.

Usage: python experiments/gen_synthetic_dataset.py --per-pattern 120 --out data/synthetic
"""
from __future__ import annotations

import argparse
import json
import os
import random
from collections import Counter

R = random.Random(623)

TABLES = ["users", "accounts", "orders", "products", "customers", "employees", "invoices", "posts",
          "comments", "sessions", "payments", "students", "courses", "tickets", "devices", "logs"]
COLS = ["id", "name", "email", "username", "status", "title", "category", "owner_id", "price",
        "created_at", "city", "role", "code", "phone", "dept", "score"]
PARAMS = ["name", "user_id", "email", "q", "term", "uid", "username", "category", "status", "keyword",
          "pid", "search", "city", "order_id", "code", "item"]
FUNCS = ["get_user", "find_items", "search", "lookup", "load_record", "fetch_orders", "user_profile",
         "list_products", "find_customer", "query_db", "report", "handle_search", "view_account",
         "get_invoice", "filter_posts", "load_student", "check_login", "export_rows"]
CURS = ["cur", "cursor", "c", "db_cursor", "csr"]
CONNS = ["conn", "db", "connection", "con", "cnx"]
LOGS = ['logger.info("query for %s", {v})', 'print("searching", {v})', 'log.debug({v})', '']


def pick(xs):
    return R.choice(xs)


def ident(xs):
    return pick(xs)


# =================================================================== PYTHON
def py_source(param):
    kind = pick(["flask", "flask", "django", "param", "param", "cli", "fastapi"])
    if kind == "flask":
        expr = pick([f'request.args.get("{param}")', f'request.form["{param}"]',
                     f'request.values.get("{param}", "")', f'request.args["{param}"]',
                     f'request.cookies.get("{param}")', f'request.get_json()["{param}"]'])
        return kind, f'@app.route("/{pick(FUNCS)}")\ndef {pick(FUNCS)}():', expr, "from flask import request"
    if kind == "django":
        expr = pick([f'request.GET.get("{param}")', f'request.POST["{param}"]', f'request.GET["{param}"]'])
        return kind, f"def {pick(FUNCS)}(request):", expr, ""
    if kind == "fastapi":
        return kind, f"async def {pick(FUNCS)}({param}: str, db=Depends(get_db)):", param, \
            "from fastapi import Depends"
    if kind == "cli":
        expr = pick([f'input("{param}: ")', "sys.argv[1]", f'os.environ.get("{param.upper()}")'])
        return kind, f"def {pick(FUNCS)}():", expr, "import sys, os"
    return kind, f"def {pick(FUNCS)}({pick(CONNS)}, {param}):", param, ""


def py_db():
    drv = pick(["sqlite3", "psycopg2", "pymysql"])
    ph = "?" if drv == "sqlite3" else "%s"
    c, k = pick(CONNS), pick(CURS)
    setup = pick([
        [f"{c} = {drv}.connect(DB_PATH)" if drv == "sqlite3" else f"{c} = {drv}.connect(**DB_CONFIG)", f"{k} = {c}.cursor()"],
        [f"{k} = get_db().cursor()"],
        [f"{k} = {c}.cursor()"] if c else [],
    ])
    return drv, ph, k, setup


def py_wrap(header, imports, setup, body, var=None):
    lines = [l for l in imports.split("\n") if l] + ([""] if imports else [])
    lines.append(header)
    if R.random() < 0.3:
        lines.append('    """' + pick(["Look up rows.", "Search endpoint.", "Fetch data for the view.",
                                          "Return matching records."]) + '"""')
    if var and R.random() < 0.35:
        lg = pick(LOGS)
        if lg:
            lines.append("    " + lg.format(v=var))
    lines += ["    " + s for s in setup]
    use_try = R.random() < 0.25
    if use_try:
        lines.append("    try:")
        lines += ["        " + b for b in body]
        lines.append("    except Exception as exc:")
        lines.append("        raise RuntimeError(exc)")
    else:
        lines += ["    " + b for b in body]
    tail = pick(["return {k}.fetchall()", "return {k}.fetchone()", "rows = {k}.fetchall()\n    return rows",
                 "return [dict(r) for r in {k}.fetchall()]", "{c}.commit()"])
    return lines, tail


def gen_python(pattern):
    """Return (code, label)."""
    p = pick(PARAMS)
    t, col, col2 = pick(TABLES), pick(COLS), pick(COLS)
    kind, header, src, imports = py_source(p)
    drv, ph, k, setup = py_db()
    imports = "\n".join(x for x in [f"import {drv}", imports] if x)
    v = p if kind in ("param", "fastapi") else pick(["value", p, "arg", "term", "user_input", "data"])
    get = [] if kind in ("param", "fastapi") else [f"{v} = {src}"]
    q = pick([x for x in ["sql", "query", "q", "stmt", "sql_query"] if x != v])
    sel = pick([f"SELECT * FROM {t}", f"SELECT {col}, {col2} FROM {t}", f"SELECT id FROM {t}",
                f"SELECT COUNT(*) FROM {t}"])
    body = []
    label = 1
    if pattern == "py_fstring":
        body = get + [f'{k}.execute(f"{sel} WHERE {col} = \'{{{v}}}\'")']
    elif pattern == "py_fstring_var":
        body = get + [f'{q} = f"{sel} WHERE {col} = \'{{{v}}}\' AND {col2} = 1"', f"{k}.execute({q})"]
    elif pattern == "py_concat":
        body = get + [f'{q} = "{sel} WHERE {col} = \'" + {v} + "\'"', f"{k}.execute({q})"]
    elif pattern == "py_concat_numeric":
        body = get + [f'{k}.execute("{sel} WHERE id = " + str({v}))']
    elif pattern == "py_percent":
        body = get + [f'{k}.execute("{sel} WHERE {col} = \'%s\'" % {v})']
    elif pattern == "py_format":
        body = get + [f'{q} = "{sel} WHERE {col} = \'{{}}\' LIMIT 50".format({v})', f"{k}.execute({q})"]
    elif pattern == "py_builder":
        body = get + [f'{q} = "{sel} WHERE 1=1"', f"if {v}:",
                      f'    {q} += " AND {col} LIKE \'%" + {v} + "%\'"', f"{k}.execute({q})"]
    elif pattern == "py_join":
        body = get + [f'parts = ["{sel} WHERE {col} =", "\'" + {v} + "\'"]', f'{k}.execute(" ".join(parts))']
    elif pattern == "py_orderby":
        body = get + [f'{k}.execute(f"{sel} ORDER BY {{{v}}}")']
    elif pattern == "py_escaped":
        body = get + [f'{v} = {v}.replace("\'", "\'\'")',
                      f'{k}.execute("{sel} WHERE {col} = \'%s\'" % {v})']
    elif pattern == "py_second_order":
        body = get + [f'{k}.execute("SELECT {col} FROM {t} WHERE id = {ph}", ({v},))',
                      f"stored = {k}.fetchone()[0]",
                      f'{k}.execute("SELECT * FROM {pick(TABLES)} WHERE {col2} = \'" + stored + "\'")']
    elif pattern == "py_helper":
        hb = f"def build_query({v}):\n    return \"{sel} WHERE {col} = '\" + {v} + \"'\"\n\n"
        lines, tail = py_wrap(header, imports, setup, get + [f"{k}.execute(build_query({v}))"], v)
        return hb + "\n".join(lines + ["    " + tail.format(k=k, c=pick(CONNS))]), 1
    elif pattern == "py_django_raw":
        body = get + [f'rows = {t.title()[:-1]}.objects.raw(f"SELECT * FROM app_{t} WHERE {col} = \'{{{v}}}\'")',
                      "return list(rows)"]
        lines = [header] + ["    " + b for b in body]
        return "\n".join(lines), 1
    elif pattern == "py_sqlalchemy_text":
        body = get + [f'result = session.execute(text(f"{sel} WHERE {col} = \'{{{v}}}\'"))',
                      "return result.fetchall()"]
        return "\n".join(["from sqlalchemy import text", "", header] + ["    " + b for b in body]), 1
    elif pattern == "py_pandas":
        body = get + [f'df = pd.read_sql("{sel} WHERE {col} = \'" + {v} + "\'", engine)', "return df"]
        return "\n".join(["import pandas as pd", "", header] + ["    " + b for b in body]), 1
    # ------------------------------------------------------------ safe
    else:
        label = 0
        if pattern == "py_safe_param":
            body = get + [f'{k}.execute("{sel} WHERE {col} = {ph}", ({v},))']
        elif pattern == "py_safe_param_var":
            body = get + [f'{q} = "{sel} WHERE {col} = {ph} AND {col2} = {ph}"', f"{k}.execute({q}, ({v}, 1))"]
        elif pattern == "py_safe_named":
            body = get + [f'{k}.execute("{sel} WHERE {col} = %({v})s", {{"{v}": {v}}})']
        elif pattern == "py_safe_like":
            body = get + [f'{k}.execute("{sel} WHERE {col} LIKE {ph}", ("%" + {v} + "%",))']
        elif pattern == "py_safe_int":
            body = get + [f"{v} = int({v})", f'{k}.execute("{sel} WHERE id = %d" % {v})']
        elif pattern == "py_safe_const_concat":
            body = [f'TABLE = "{t}"', f'{k}.execute("SELECT * FROM " + TABLE + " WHERE id = {ph}", (1,))'] + get[:0]
        elif pattern == "py_safe_allowlist":
            body = get + [f'if {v} not in ("{col}", "{col2}", "id"):', '    raise ValueError("bad column")',
                          f'{k}.execute(f"{sel} ORDER BY {{{v}}}")']
        elif pattern == "py_safe_isdigit":
            body = get + [f"if not str({v}).isdigit():", "    return None",
                          f'{k}.execute("{sel} WHERE id = " + str({v}))']
        elif pattern == "py_safe_constant":
            body = [f'{k}.execute("{sel} WHERE {col} IS NOT NULL ORDER BY id DESC LIMIT 20")']
        elif pattern == "py_safe_overwrite":
            body = get + [f'{v} = "{pick(["admin", "guest", "default"])}"',
                          f'{k}.execute("{sel} WHERE {col} = \'" + {v} + "\'")']
        elif pattern == "py_safe_in_list":
            body = get + [f'ids = [int(x) for x in str({v}).split(",")]',
                          f'marks = ",".join(["{ph}"] * len(ids))',
                          f'{k}.execute("{sel} WHERE id IN (" + marks + ")", ids)']
        elif pattern == "py_safe_orm":
            body = get + [f"return {t.title()[:-1]}.objects.filter({col}={v}).values()"]
            return "\n".join([header] + ["    " + b for b in body]), 0
        elif pattern == "py_safe_sqlalchemy":
            body = get + [f'result = session.execute(text("{sel} WHERE {col} = :{col}"), {{"{col}": {v}}})',
                          "return result.fetchall()"]
            return "\n".join(["from sqlalchemy import text", "", header] + ["    " + b for b in body]), 0
        elif pattern == "py_safe_django_raw":
            body = get + [f'return list({t.title()[:-1]}.objects.raw("SELECT * FROM app_{t} WHERE {col} = %s", [{v}]))']
            return "\n".join([header] + ["    " + b for b in body]), 0
        else:
            raise ValueError(pattern)
    lines, tail = py_wrap(header, imports, setup, body, v)
    lines.append("    " + tail.format(k=k, c=pick(CONNS)))
    return "\n".join(lines), label


PY_VULN = ["py_fstring", "py_fstring_var", "py_concat", "py_concat_numeric", "py_percent", "py_format",
           "py_builder", "py_join", "py_orderby", "py_escaped", "py_second_order", "py_helper",
           "py_django_raw", "py_sqlalchemy_text", "py_pandas"]
PY_SAFE = ["py_safe_param", "py_safe_param_var", "py_safe_named", "py_safe_like", "py_safe_int",
           "py_safe_const_concat", "py_safe_allowlist", "py_safe_isdigit", "py_safe_constant",
           "py_safe_overwrite", "py_safe_in_list", "py_safe_orm", "py_safe_sqlalchemy", "py_safe_django_raw"]


# =================================================================== JAVA
def java_source(param):
    kind = pick(["servlet", "servlet", "spring", "param"])
    m = pick(FUNCS)
    m = m.split("_")[0] + "".join(w.title() for w in m.split("_")[1:])
    if kind == "servlet":
        hdr = f"protected void {m}(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {{"
        expr = pick([f'request.getParameter("{param}")', f'request.getHeader("{param}")',
                     f'request.getParameterValues("{param}")[0]'])
        return hdr, expr, True
    if kind == "spring":
        hdr = f'@GetMapping("/{m}")\npublic List<Map<String, Object>> {m}(@RequestParam String {param}) {{'
        return hdr, param, False
    return f"public ResultSet {m}(Connection conn, String {param}) throws SQLException {{", param, False


def gen_java(pattern):
    p = pick(PARAMS)
    p = p.split("_")[0] + "".join(w.title() for w in p.split("_")[1:])
    t, col, col2 = pick(TABLES), pick(COLS), pick(COLS)
    hdr, src, needs_get = java_source(p)
    v = pick(["value", p, "input", "term", "userInput"]) if needs_get else src
    get = [f"String {v} = {src};"] if needs_get else []
    conn = pick(["conn", "connection", "con"])
    getc = [f"Connection {conn} = DatabaseHelper.getConnection();"] if R.random() < 0.6 else \
           [f"Connection {conn} = dataSource.getConnection();"]
    q = pick([x for x in ["sql", "query", "stmtText", "sqlQuery"] if x != v])
    sel = pick([f"SELECT * FROM {t}", f"SELECT {col}, {col2} FROM {t}", f"SELECT id FROM {t}"])
    st = pick(["stmt", "statement", "st"])
    label = 1
    if pattern == "java_concat":
        body = get + getc + [f'String {q} = "{sel} WHERE {col} = \'" + {v} + "\'";',
                             f"Statement {st} = {conn}.createStatement();",
                             f"ResultSet rs = {st}.executeQuery({q});"]
    elif pattern == "java_concat_inline":
        body = get + getc + [f"Statement {st} = {conn}.createStatement();",
                             f'ResultSet rs = {st}.executeQuery("{sel} WHERE {col} = \'" + {v} + "\'");']
    elif pattern == "java_format":
        body = get + getc + [f'String {q} = String.format("{sel} WHERE {col} = \'%s\'", {v});',
                             f"{conn}.createStatement().execute({q});"]
    elif pattern == "java_builder":
        body = get + getc + [f'StringBuilder sb = new StringBuilder("{sel} WHERE 1=1");',
                             f'sb.append(" AND {col} = \'").append({v}).append("\'");',
                             f"Statement {st} = {conn}.createStatement();",
                             f"{st}.executeQuery(sb.toString());"]
    elif pattern == "java_prepared_concat":
        body = get + getc + [f'PreparedStatement ps = {conn}.prepareStatement("{sel} WHERE {col} = \'" + {v} + "\'");',
                             "ResultSet rs = ps.executeQuery();"]
    elif pattern == "java_jdbctemplate":
        body = get + [f'List<Map<String, Object>> rows = jdbcTemplate.queryForList("{sel} WHERE {col} = \'" + {v} + "\'");']
    elif pattern == "java_orderby":
        body = get + getc + [f'String {q} = "{sel} ORDER BY " + {v};',
                             f"ResultSet rs = {conn}.createStatement().executeQuery({q});"]
    elif pattern == "java_update":
        body = get + getc + [f'int n = {conn}.createStatement().executeUpdate("UPDATE {t} SET {col} = \'" + {v} + "\' WHERE id = 1");']
    elif pattern == "java_hql":
        body = get + [f'List<?> res = session.createQuery("FROM {t.title()[:-1]} WHERE {col} = \'" + {v} + "\'").list();']
    elif pattern == "java_batch":
        body = get + getc + [f"Statement {st} = {conn}.createStatement();",
                             f'{st}.addBatch("INSERT INTO {t} ({col}) VALUES (\'" + {v} + "\')");',
                             f"{st}.executeBatch();"]
    else:
        label = 0
        if pattern == "java_safe_prepared":
            body = get + getc + [f'PreparedStatement ps = {conn}.prepareStatement("{sel} WHERE {col} = ?");',
                                 f"ps.setString(1, {v});", "ResultSet rs = ps.executeQuery();"]
        elif pattern == "java_safe_prepared_var":
            body = get + getc + [f'String {q} = "{sel} WHERE {col} = ? AND {col2} = ?";',
                                 f"PreparedStatement ps = {conn}.prepareStatement({q});",
                                 f"ps.setString(1, {v});", "ps.setInt(2, 1);", "ResultSet rs = ps.executeQuery();"]
        elif pattern == "java_safe_jdbctemplate":
            body = get + [f'List<Map<String, Object>> rows = jdbcTemplate.queryForList("{sel} WHERE {col} = ?", {v});']
        elif pattern == "java_safe_parseint":
            body = get + getc + [f"int id = Integer.parseInt({v});",
                                 f'ResultSet rs = {conn}.createStatement().executeQuery("{sel} WHERE id = " + id);']
        elif pattern == "java_safe_constant":
            body = getc + [f'ResultSet rs = {conn}.createStatement().executeQuery("{sel} WHERE {col} IS NOT NULL");']
        elif pattern == "java_safe_allowlist":
            body = get + getc + [f'if (!Arrays.asList("{col}", "{col2}", "id").contains({v})) {{',
                                 '    throw new IllegalArgumentException("bad sort column");', "}",
                                 f'ResultSet rs = {conn}.createStatement().executeQuery("{sel} ORDER BY " + {v});']
        elif pattern == "java_safe_overwrite":
            body = get + getc + [f'{v} = "{pick(["guest", "default", "admin"])}";' if needs_get else f'String fixed = "guest";',
                                 f'ResultSet rs = {conn}.createStatement().executeQuery("{sel} WHERE {col} = \'" + {v if needs_get else "fixed"} + "\'");']
        elif pattern == "java_safe_jpa":
            body = get + [f'List<?> res = em.createQuery("FROM {t.title()[:-1]} u WHERE u.{col} = :v").setParameter("v", {v}).getResultList();']
        elif pattern == "java_safe_const_concat":
            body = getc + [f'String table = "{t}";',
                           f'PreparedStatement ps = {conn}.prepareStatement("SELECT * FROM " + table + " WHERE id = ?");',
                           "ps.setInt(1, 7);", "ResultSet rs = ps.executeQuery();"]
        else:
            raise ValueError(pattern)
    lines = [hdr] + ["    " + b for b in body]
    if R.random() < 0.3:
        lines.insert(1, f"    // {pick(['look up records', 'search handler', 'TODO: paging', 'fetch rows'])}")
    joined = " ".join(body)
    if "HttpServletResponse" in hdr:
        ret = 'response.getWriter().println("ok");'
    elif "List<Map" in hdr:
        ret = "return rows;" if "rows" in joined else "return java.util.Collections.emptyList();"
    else:
        ret = "return rs;" if "ResultSet rs" in joined else "return null;"
    lines.append("    " + ret)
    lines.append("}")
    return "\n".join(lines), label


JAVA_VULN = ["java_concat", "java_concat_inline", "java_format", "java_builder", "java_prepared_concat",
             "java_jdbctemplate", "java_orderby", "java_update", "java_hql", "java_batch"]
JAVA_SAFE = ["java_safe_prepared", "java_safe_prepared_var", "java_safe_jdbctemplate", "java_safe_parseint",
             "java_safe_constant", "java_safe_allowlist", "java_safe_overwrite", "java_safe_jpa",
             "java_safe_const_concat"]


# =================================================================== JAVASCRIPT
def js_source(param):
    kind = pick(["express", "express", "param"])
    fn = pick(FUNCS)
    fn = fn.split("_")[0] + "".join(w.title() for w in fn.split("_")[1:])
    if kind == "express":
        hdr = pick([f"app.get('/{fn}', async (req, res) => {{", f"router.post('/{fn}', async function (req, res) {{",
                    f"async function {fn}(req, res) {{"])
        expr = pick([f"req.query.{param}", f"req.body.{param}", f"req.params.{param}", f"req.query['{param}']"])
        return hdr, expr, True, ("});" if hdr.startswith(("app.", "router.")) else "}")
    return f"async function {fn}(db, {param}) {{", param, False, "}"


def gen_js(pattern):
    p = pick(PARAMS)
    p = p.split("_")[0] + "".join(w.title() for w in p.split("_")[1:])
    t, col, col2 = pick(TABLES), pick(COLS), pick(COLS)
    hdr, src, needs_get, close = js_source(p)
    v = pick(["value", p, "input", "term", "userInput"]) if needs_get else src
    decl = pick(["const", "let", "var"])
    get = [f"{decl} {v} = {src};"] if needs_get else []
    db = pick(["db", "connection", "pool", "client"])
    q = pick([x for x in ["sql", "query", "stmt", "sqlText"] if x != v])
    sel = pick([f"SELECT * FROM {t}", f"SELECT {col}, {col2} FROM {t}", f"SELECT id FROM {t}"])
    label = 1
    if pattern == "js_concat":
        body = get + [f"const {q} = \"{sel} WHERE {col} = '\" + {v} + \"'\";",
                      f"{db}.query({q}, (err, rows) => {{ if (err) throw err; res.json(rows); }});"]
    elif pattern == "js_template":
        body = get + [f"const rows = await {db}.query(`{sel} WHERE {col} = '${{{v}}}'`);"]
    elif pattern == "js_template_var":
        body = get + [f"const {q} = `{sel} WHERE {col} = '${{{v}}}' AND {col2} IS NOT NULL`;",
                      f"const result = await {db}.query({q});"]
    elif pattern == "js_sequelize":
        body = get + [f"const rows = await sequelize.query(\"{sel} WHERE {col} = '\" + {v} + \"'\", {{ type: QueryTypes.SELECT }});"]
    elif pattern == "js_knex_raw":
        body = get + [f"const rows = await knex.raw(`{sel} WHERE {col} = '${{{v}}}'`);"]
    elif pattern == "js_sqlite":
        body = get + [f"{db}.all(\"{sel} WHERE {col} = '\" + {v} + \"'\", (err, rows) => res.json(rows));"]
    elif pattern == "js_orderby":
        body = get + [f"const rows = await {db}.query(`{sel} ORDER BY ${{{v}}}`);"]
    elif pattern == "js_numeric":
        body = get + [f"const rows = await {db}.query('{sel} WHERE id = ' + {v});"]
    elif pattern == "js_builder":
        body = get + [f"let {q} = '{sel} WHERE 1=1';", f"if ({v}) {{",
                      f"  {q} += \" AND {col} LIKE '%\" + {v} + \"%'\";", "}",
                      f"const rows = await {db}.query({q});"]
    else:
        label = 0
        if pattern == "js_safe_qmark":
            body = get + [f"{db}.query('{sel} WHERE {col} = ?', [{v}], (err, rows) => res.json(rows));"]
        elif pattern == "js_safe_pg":
            body = get + [f"const result = await {db}.query('{sel} WHERE {col} = $1', [{v}]);"]
        elif pattern == "js_safe_sequelize":
            body = get + [f"const rows = await sequelize.query('{sel} WHERE {col} = ?', {{ replacements: [{v}], type: QueryTypes.SELECT }});"]
        elif pattern == "js_safe_knex":
            body = get + [f"const rows = await knex('{t}').where('{col}', {v}).select('*');"]
        elif pattern == "js_safe_parseint":
            body = get + [f"const id = parseInt({v}, 10);",
                          f"const rows = await {db}.query('{sel} WHERE id = ' + id);"]
        elif pattern == "js_safe_constant":
            body = [f"const rows = await {db}.query('{sel} WHERE {col} IS NOT NULL LIMIT 20');"]
        elif pattern == "js_safe_allowlist":
            body = get + [f"if (!['{col}', '{col2}', 'id'].includes({v})) {{", "  throw new Error('bad column');",
                          "}", f"const rows = await {db}.query(`{sel} ORDER BY ${{{v}}}`);"]
        elif pattern == "js_safe_const_template":
            body = [f"const table = '{t}';", f"const rows = await {db}.query(`SELECT * FROM ${{table}} WHERE id = ?`, [7]);"]
        else:
            raise ValueError(pattern)
    lines = [hdr] + ["  " + b for b in body]
    if R.random() < 0.3:
        lines.insert(1, f"  // {pick(['search endpoint', 'load rows', 'TODO paging', 'lookup'])}")
    if not any("res.json" in b for b in body) and needs_get and R.random() < 0.6:
        lines.append("  res.json(rows);" if "const rows" in "".join(body) else
                     ("  res.json(result);" if "const result" in "".join(body) else "  res.end();"))
    lines.append(close)
    return "\n".join(lines), label


JS_VULN = ["js_concat", "js_template", "js_template_var", "js_sequelize", "js_knex_raw", "js_sqlite",
           "js_orderby", "js_numeric", "js_builder"]
JS_SAFE = ["js_safe_qmark", "js_safe_pg", "js_safe_sequelize", "js_safe_knex", "js_safe_parseint",
           "js_safe_constant", "js_safe_allowlist", "js_safe_const_template"]

# Families held out entirely for the unseen-pattern test (never seen in training)
HELD_OUT = {"py_second_order", "py_pandas", "py_safe_in_list", "py_safe_isdigit",
            "java_hql", "java_batch", "java_safe_jpa",
            "js_knex_raw", "js_builder", "js_safe_knex"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--per-pattern", type=int, default=120)
    ap.add_argument("--out", default="data/synthetic")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    rows, seen = [], set()
    for lang, gen, pats in [("python", gen_python, PY_VULN + PY_SAFE), ("java", gen_java, JAVA_VULN + JAVA_SAFE),
                            ("javascript", gen_js, JS_VULN + JS_SAFE)]:
        for pat in pats:
            made, tries = 0, 0
            while made < a.per_pattern and tries < a.per_pattern * 20:
                tries += 1
                code, label = gen(pat)
                if code in seen:
                    continue
                seen.add(code)
                rows.append({"language": lang, "pattern": pat, "label": label, "code": code,
                             "held_out": pat in HELD_OUT})
                made += 1
    R.shuffle(rows)
    for i, r in enumerate(rows):
        r["id"] = f"syn-{i:05d}"
    # split: held-out families -> 'unseen'; the rest 70/15/15 stratified by pattern
    by_pat = {}
    for r in rows:
        by_pat.setdefault(r["pattern"], []).append(r)
    for pat, rs in by_pat.items():
        for j, r in enumerate(rs):
            if r["held_out"]:
                r["split"] = "unseen"
            else:
                f = j / len(rs)
                r["split"] = "train" if f < 0.70 else ("val" if f < 0.85 else "test")
    with open(os.path.join(a.out, "synthetic_dataset.jsonl"), "w", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r) + "\n")
    stats = Counter((r["language"], r["split"], r["label"]) for r in rows)
    with open(os.path.join(a.out, "stats.json"), "w") as fh:
        json.dump({"total": len(rows), "patterns": len(by_pat),
                   "by_lang_split_label": {"|".join(map(str, k)): v for k, v in sorted(stats.items())}}, fh, indent=1)
    print(len(rows), "samples,", len(by_pat), "patterns")
    for k, v in sorted(stats.items()):
        print(k, v)


if __name__ == "__main__":
    main()
