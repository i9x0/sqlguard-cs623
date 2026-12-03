"""RQ4 - automated prevention: are the generated fixes correct?

1. Exploit-based validation (Python, executed on SQLite): executable vulnerable functions are
   attacked before and after the automatic fix; benign inputs must give identical results.
2. Static validation (all languages): for every vulnerable synthetic sample, OWASP Benchmark
   true-positive and real-app vulnerability: fix produced? patched file parses? re-scan clean?

Output: results/autofix.json, results/autofix_examples.md
"""
import json
import os
import sqlite3
import sys
import traceback
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
from sqlguard.engine import analyze_source, attach_fix          # noqa: E402
from sqlguard.fixers.python_fixer import fix_source             # noqa: E402

# ------------------------------------------------------------------ 1. executable cases
EXEC_CASES = {
    "fstring": 'def f(conn, name):\n    return conn.execute(f"SELECT id FROM users WHERE name = \'{name}\'").fetchall()\n',
    "concat": 'def f(conn, name):\n    q = "SELECT id FROM users WHERE name = \'" + name + "\'"\n    return conn.execute(q).fetchall()\n',
    "percent": 'def f(conn, name):\n    return conn.execute("SELECT id FROM users WHERE name = \'%s\'" % name).fetchall()\n',
    "format": 'def f(conn, name):\n    q = "SELECT id FROM users WHERE name = \'{}\' ORDER BY id".format(name)\n    return conn.execute(q).fetchall()\n',
    "numeric": 'def f(conn, uid):\n    return conn.execute("SELECT name FROM users WHERE id = " + str(uid)).fetchall()\n',
    "like": 'def f(conn, term):\n    return conn.execute("SELECT id FROM users WHERE name LIKE \'%" + term + "%\'").fetchall()\n',
    "two_values": 'def f(conn, name, pw):\n    q = "SELECT id FROM users WHERE name = \'" + name + "\' AND pw = \'" + pw + "\'"\n    return conn.execute(q).fetchall()\n',
    "builder": 'def f(conn, name):\n    q = "SELECT id FROM users WHERE 1=1"\n    q += " AND name = \'" + name + "\'"\n    return conn.execute(q).fetchall()\n',
    "escaped": 'def f(conn, name):\n    name = name.replace("\'", "\'\'")\n    return conn.execute("SELECT id FROM users WHERE name = \'%s\' AND 1" % name).fetchall()\n',
    "orderby": 'def f(conn, col):\n    return conn.execute(f"SELECT name FROM users ORDER BY {col}").fetchall()\n',
    "update": 'def f(conn, name):\n    conn.execute(f"UPDATE users SET pw = \'reset\' WHERE name = \'{name}\'")\n    return conn.execute("SELECT COUNT(*) FROM users WHERE pw = \'reset\'").fetchall()\n',
    "format_kw": 'def f(conn, name):\n    return conn.execute("SELECT id FROM users WHERE name = \'{n}\'".format(n=name)).fetchall()\n',
}
BENIGN = {"name": ["alice", "bob", "O'Brien", "nobody"], "uid": [1, 2, 99], "term": ["li", "o", "zz"],
          "pw": ["pw1", "x"], "col": ["name", "id"]}
ATTACKS = {
    "name": ["x' OR '1'='1", "' UNION SELECT pw FROM users--", "alice'--"],
    "uid": ["0 OR 1=1", "1 UNION SELECT pw FROM users"],
    "term": ["%' OR '1'='1' --"],
    "pw": ["' OR '1'='1"],
    "col": ["(CASE WHEN (SELECT substr(pw,1,1) FROM users WHERE name='admin')='s' THEN name ELSE id END)",
            "name; DROP TABLE users"],
}


def fresh_db():
    c = sqlite3.connect(":memory:")
    c.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, pw TEXT)")
    c.executemany("INSERT INTO users (name, pw) VALUES (?, ?)",
                  [("alice", "pw1"), ("bob", "pw2"), ("O'Brien", "pw3"), ("admin", "s3cret")])
    return c


def call(src, args):
    ns = {}
    exec(compile(src, "<case>", "exec"), ns)
    conn = fresh_db()
    try:
        return ("ok", ns["f"](conn, *args))
    except Exception as e:  # noqa: BLE001
        return ("error", type(e).__name__)


def exploit_validation():
    import inspect
    out = {}
    for name, src in EXEC_CASES.items():
        fixed_src, n = fix_source("import sqlite3\n" + src)
        ns = {}
        exec(compile(src, "<c>", "exec"), ns)
        params = list(inspect.signature(ns["f"]).parameters)[1:]
        rec = {"fixes_applied": n, "fixed_code": fixed_src.split("\n", 1)[1]}
        # benign equivalence (only on inputs that do not themselves break the vulnerable query)
        eq, tot = 0, 0
        import itertools
        for combo in itertools.product(*[BENIGN[p] for p in params]):
            o = call(src, combo)
            if o[0] == "error":
                continue            # e.g. O'Brien crashes the vulnerable version -> fix improves robustness
            tot += 1
            eq += int(call(fixed_src, combo) == o)
        crash_fixed = sum(call(src, c)[0] == "error" and call(fixed_src, c)[0] == "ok"
                          for c in itertools.product(*[BENIGN[p] for p in params]))
        rec["benign_equivalent"] = f"{eq}/{tot}"
        rec["benign_inputs_that_crashed_before_and_work_after"] = crash_fixed
        # attacks
        succ_before, succ_after, n_att = 0, 0, 0
        for p_i, p in enumerate(params):
            for atk in ATTACKS[p]:
                args = [BENIGN[q][0] for q in params]
                args[p_i] = atk
                benign = call(src, [BENIGN[q][0] for q in params])
                before = call(src, args)
                after = call(fixed_src, args)
                n_att += 1
                # an attack "succeeds" if it changes the result set vs. what the literal input should return,
                # i.e. returns rows/data the benign query would not, or executes a different statement
                lit_after_expected = ("ok", [])
                if name == "orderby":
                    ok_before = before[0] == "ok"
                    ok_after = after[0] == "ok"
                    succ_before += int(ok_before)
                    succ_after += int(ok_after)
                else:
                    succ_before += int(before[0] == "ok" and before[1] not in ([], benign[1]) or
                                       (name == "update" and before[0] == "ok" and before[1] != [(1,)]))
                    succ_after += int(after[0] == "ok" and after[1] not in ([], benign[1], [(0,)]) and
                                      not (name == "update" and after[1] in ([(0,)], [(1,)])))
        rec["attacks"] = n_att
        rec["attacks_successful_before"] = succ_before
        rec["attacks_successful_after"] = succ_after
        out[name] = rec
    return out


# ------------------------------------------------------------------ 2. static validation
def parses(code, lang):
    try:
        if lang == "python":
            import ast
            ast.parse(code)
        elif lang == "java":
            import javalang
            try:
                javalang.parse.parse(code)
            except Exception:
                javalang.parse.parse("class __W { " + code + "\n}")
        else:
            import esprima
            esprima.parseScript(code)
        return True
    except Exception:
        return False


def apply_fix(code, fx):
    lines = code.split("\n")
    return "\n".join(lines[:fx.start_line - 1] + fx.replacement.split("\n") + lines[fx.end_line:])


def fix_file(code, lang, rounds=8):
    """Apply fixes one at a time until no fixable vulnerable sink remains."""
    applied, kinds = 0, []
    for _ in range(rounds):
        sites, an = analyze_source(code, lang)
        vul = [s for s in sites if s.dynamic and s.static_score >= 0.5]
        done = False
        for s in vul:
            attach_fix(s, code, an)
            if s.fix is None:
                continue
            new = apply_fix(code, s.fix)
            if new != code and parses(new, lang):
                code, applied, done = new, applied + 1, True
                kinds.append(s.fix.kind)
                break
        if not done:
            break
    return code, applied, kinds


def static_validation():
    res = defaultdict(lambda: defaultdict(int))
    examples = []
    rows = [json.loads(l) for l in open(os.path.join(ROOT, "data", "synthetic", "synthetic_dataset.jsonl"), encoding="utf-8")]
    items = [(f"synthetic-{r['language']}", r["language"], r["code"], r["pattern"]) for r in rows
             if r["label"] == 1 and r["split"] in ("test", "unseen")]
    import csv
    for g in csv.DictReader(open(os.path.join(ROOT, "data", "owasp_benchmark_sqli_ground_truth.csv"), encoding="utf-8")):
        if g["label"] == "1":
            items.append(("owasp-benchmark", "java",
                          open(os.path.join(ROOT, "external", "BenchmarkJava", g["file"]), encoding="utf-8").read(), g["sink"]))
    seen = set()
    for g in csv.DictReader(open(os.path.join(ROOT, "data", "realworld_ground_truth.csv"), encoding="utf-8")):
        if g["label"] == "1" and (g["repo"], g["file"]) not in seen:
            seen.add((g["repo"], g["file"]))
            items.append((f"real-{g['repo']}", g["language"],
                          open(os.path.join(ROOT, "external", g["repo"], g["file"]), encoding="utf-8", errors="replace").read(),
                          g["file"]))
    by_pattern = defaultdict(lambda: [0, 0])
    for group, lang, code, tag in items:
        r = res[group]
        r["n"] += 1
        try:
            before = [s for s in analyze_source(code, lang)[0] if s.dynamic and s.static_score >= 0.5]
            new, n, kinds = fix_file(code, lang)
            after = [s for s in analyze_source(new, lang)[0] if s.dynamic and s.static_score >= 0.5]
        except Exception:
            r["error"] += 1
            continue
        r["vulnerable_sinks_before"] += len(before)
        r["vulnerable_sinks_after"] += len(after)
        r["fixes_applied"] += n
        r["files_with_fix"] += int(n > 0)
        r["files_fully_clean_after"] += int(not after)
        r["parses_after"] += int(parses(new, lang))
        for k in kinds:
            r["kind_" + k] += 1
        if group.startswith("synthetic"):
            by_pattern[tag][0] += 1
            by_pattern[tag][1] += int(not after)
        if (group.startswith("real") or (group == "owasp-benchmark" and len(examples) < 6)) and n:
            import difflib
            diff = "\n".join(difflib.unified_diff(code.splitlines(), new.splitlines(), "before", "after", lineterm="", n=1))
            examples.append(f"### {group}: {tag}\n\n```diff\n{diff}\n```\n")
    return {k: dict(v) for k, v in res.items()}, {k: {"n": v[0], "clean_after_fix": v[1]} for k, v in by_pattern.items()}, examples


def main():
    out = {"exploit_validation": exploit_validation()}
    sv, bp, ex = static_validation()
    out["static_validation"] = sv
    out["synthetic_by_pattern"] = bp
    with open(os.path.join(ROOT, "results", "autofix.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    with open(os.path.join(ROOT, "results", "autofix_examples.md"), "w", encoding="utf-8") as fh:
        fh.write("# Automatic fix examples\n\n" + "\n".join(ex))
    for k, v in out["exploit_validation"].items():
        print(k, {x: v[x] for x in v if x != "fixed_code"})
    for k, v in sv.items():
        print(k, v)


if __name__ == "__main__":
    main()
