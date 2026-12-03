"""Unit tests for SQLGuard.   Run:  .venv\\Scripts\\python -m unittest discover -s tests -v"""
import glob
import os
import sqlite3
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

from sqlguard.engine import Engine, analyze_source, attach_fix          # noqa: E402
from sqlguard.fixers.python_fixer import fix_source                     # noqa: E402
from sqlguard.runtime.guard import QueryGuard, GuardedConnection, SQLInjectionBlocked, skeleton  # noqa: E402
from sqlguard.sqlfrag import parameterize                               # noqa: E402


def top(code, lang):
    sites, _ = analyze_source(code, lang)
    return max(sites, key=lambda s: s.static_score) if sites else None


class TestSourceHygiene(unittest.TestCase):
    def test_no_control_characters(self):
        """Regression: patch scripts once wrote literal backspaces instead of regex \\b."""
        for p in glob.glob(os.path.join(ROOT, "src", "**", "*.py"), recursive=True):
            with open(p, encoding="utf-8") as fh:
                s = fh.read()
            bad = {c for c in s if ord(c) < 32 and c not in "\n\r\t"}
            self.assertFalse(bad, f"{p} contains control characters {bad}")


class TestSqlFrag(unittest.TestCase):
    cc = staticmethod(lambda ps: " + ".join(repr(t) if k == "lit" else t for k, t in ps))

    def test_quoted_value(self):
        r = parameterize([("lit", "SELECT * FROM u WHERE n = '"), ("expr", "x"), ("lit", "'")], lambda i: "?", self.cc)
        self.assertEqual(r.template, "SELECT * FROM u WHERE n = ?")
        self.assertEqual(r.params, ["x"])

    def test_like_wildcards(self):
        r = parameterize([("lit", "SELECT 1 WHERE a LIKE '%"), ("expr", "q"), ("lit", "%'")], lambda i: "?", self.cc)
        self.assertEqual(r.template, "SELECT 1 WHERE a LIKE ?")
        self.assertEqual(r.params, ["'%' + q + '%'"])

    def test_identifier(self):
        r = parameterize([("lit", "SELECT * FROM t ORDER BY "), ("expr", "c"), ("lit", " DESC")], lambda i: "?", self.cc)
        self.assertEqual(r.identifiers, ["c"])
        self.assertEqual(r.params, [])


class TestPython(unittest.TestCase):
    def test_fstring_source(self):
        s = top('from flask import request\ndef f(c):\n    n = request.args["n"]\n    c.execute(f"SELECT * FROM t WHERE a = \'{n}\'")\n', "python")
        self.assertEqual(s.construction, "fstring")
        self.assertGreaterEqual(s.static_score, 0.9)

    def test_parameterized_safe(self):
        s = top('def f(c, n):\n    c.execute("SELECT * FROM t WHERE a = ?", (n,))\n', "python")
        self.assertLess(s.static_score, 0.1)

    def test_int_cast_sanitizes(self):
        s = top('def f(c, n):\n    n = int(n)\n    c.execute("SELECT * FROM t WHERE id = %d" % n)\n', "python")
        self.assertLess(s.static_score, 0.5)

    def test_overwrite_kills_taint(self):
        s = top('def f(c, n):\n    n = "x"\n    c.execute("SELECT * FROM t WHERE a = \'" + n + "\'")\n', "python")
        self.assertLess(s.static_score, 0.5)

    def test_allowlist_guard(self):
        s = top('def f(c, col):\n    if col not in ("a", "b"):\n        raise ValueError()\n    c.execute(f"SELECT * FROM t ORDER BY {col}")\n', "python")
        self.assertLess(s.static_score, 0.5)

    def test_fix_is_correct_and_blocks_attack(self):
        src = 'import sqlite3\ndef f(conn, name):\n    return conn.execute("SELECT id FROM users WHERE name = \'" + name + "\'").fetchall()\n'
        fixed, n = fix_source(src)
        self.assertEqual(n, 1)
        ns = {}
        exec(fixed, ns)
        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE users (id INTEGER, name TEXT)")
        db.executemany("INSERT INTO users VALUES (?, ?)", [(1, "alice"), (2, "O'Brien")])
        self.assertEqual(ns["f"](db, "alice"), [(1,)])
        self.assertEqual(ns["f"](db, "O'Brien"), [(2,)])
        self.assertEqual(ns["f"](db, "x' OR '1'='1"), [])


class TestEscapingRemoval(unittest.TestCase):
    def test_expression_escape_is_dropped(self):
        src = ('from flask import request\nimport sqlite3\ndef f(conn):\n'
               '    s = request.args["s"].replace("\'", "\'\'")\n'
               '    return conn.execute("SELECT id FROM users WHERE name = \'%s\'" % s).fetchall()\n')
        fixed, n = fix_source(src)
        self.assertEqual(n, 1)
        self.assertIn('s = request.args["s"]\n', fixed)
        self.assertNotIn(".replace(", fixed)


class TestJava(unittest.TestCase):
    SERVLET = ('public void doPost(HttpServletRequest request, HttpServletResponse response) throws Exception {{\n'
               '    String p = request.getParameter("x");\n{body}\n}}')

    def test_concat_statement(self):
        s = top(self.SERVLET.format(body='    String sql = "SELECT * FROM t WHERE a = \'" + p + "\'";\n'
                                          '    Statement st = conn.createStatement();\n    st.executeQuery(sql);'), "java")
        self.assertGreaterEqual(s.static_score, 0.9)

    def test_constant_condition(self):
        s = top(self.SERVLET.format(body='    String bar;\n    int num = 106;\n    bar = (7 * 18) + num > 200 ? "safe" : p;\n'
                                          '    conn.createStatement().executeQuery("SELECT * FROM t WHERE a = \'" + bar + "\'");'), "java")
        self.assertLess(s.static_score, 0.5)

    def test_list_model(self):
        body = ('    java.util.List<String> l = new java.util.ArrayList<String>();\n    l.add("safe"); l.add(p); l.add("more");\n'
                '    l.remove(0);\n    String bar = l.get(1);\n'
                '    conn.createStatement().executeQuery("SELECT * FROM t WHERE a = \'" + bar + "\'");')
        self.assertLess(top(self.SERVLET.format(body=body), "java").static_score, 0.5)

    def test_prepared_statement_fix(self):
        code = self.SERVLET.format(body='    String sql = "SELECT * FROM t WHERE a = \'" + p + "\'";\n'
                                        '    java.sql.Statement st = conn.createStatement();\n    java.sql.ResultSet rs = st.executeQuery(sql);')
        sites, an = analyze_source(code, "java")
        s = max(sites, key=lambda x: x.static_score)
        attach_fix(s, code, an)
        self.assertIsNotNone(s.fix)
        self.assertIn("prepareStatement", s.fix.replacement)
        self.assertIn("setObject(1, p)", s.fix.replacement)


class TestJavaScript(unittest.TestCase):
    def test_template_literal(self):
        s = top("app.get('/u', async (req, res) => {\n  const r = await db.query(`SELECT * FROM u WHERE n = '${req.query.n}'`);\n});", "javascript")
        self.assertGreaterEqual(s.static_score, 0.9)

    def test_placeholder_safe(self):
        s = top("app.get('/u', (req, res) => {\n  db.query('SELECT * FROM u WHERE n = ?', [req.query.n]);\n});", "javascript")
        self.assertLess(s.static_score, 0.1)

    def test_fix(self):
        code = "app.get('/u', async (req, res) => {\n  const r = await db.query(\"SELECT * FROM u WHERE n = '\" + req.query.n + \"'\");\n});"
        sites, an = analyze_source(code, "javascript")
        attach_fix(sites[0], code, an)
        self.assertIn("'SELECT * FROM u WHERE n = ?', [req.query.n]", sites[0].fix.replacement)


class TestRuntimeGuard(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.db.execute("CREATE TABLE u (id INTEGER, n TEXT)")
        self.db.execute("INSERT INTO u VALUES (1, 'a')")

    def test_skeleton(self):
        self.assertEqual(skeleton("SELECT * FROM u WHERE n = 'x' AND id = 5"), "select * from u where n = ? and id = ?")

    def test_blocks_tautology_and_allows_benign(self):
        g = GuardedConnection(self.db, QueryGuard.load(), mode="enforce")
        g.execute("SELECT * FROM u WHERE n = 'tea; coffee -- union select'")      # benign data inside a literal
        with self.assertRaises(SQLInjectionBlocked):
            g.execute("SELECT * FROM u WHERE n = 'x' OR '1'='1'")

    def test_learn_mode(self):
        g = GuardedConnection(self.db, QueryGuard.load(), mode="learn")
        g.execute("SELECT * FROM u WHERE id = 1")
        self.assertIn("select * from u where id = ?", g.guard.allowlist)


class TestEngine(unittest.TestCase):
    def test_scan_sample_dir(self):
        eng = Engine(ml="tfidf")
        sites = eng.scan_paths([os.path.join(ROOT, "tests", "samples")])
        vul = [s for s in sites if s.decision == "vulnerable"]
        self.assertGreaterEqual(len(vul), 4)
        self.assertTrue(all(s.ml_score is not None for s in vul))


if __name__ == "__main__":
    unittest.main()
