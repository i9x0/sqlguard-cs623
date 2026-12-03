# Real-world evaluation corpus: summary

Built 2026-11-26 from the shallow clones listed in `external/SOURCES.md`. All repositories were read as text only.
Nothing was installed, built, imported or run.

Files
- `data/realworld_ground_truth.csv`: vulpy, dvpwa, pygoat, dvna (46 sink rows). Labels come from reading the data flow by hand.
- `data/owasp_benchmark_sqli_ground_truth.csv`: OWASP Benchmark Java v1.2, every `sqli` test case (504 rows, one sink each). Labels come from the official `expectedresults-1.2.csv`.

Columns: `repo,file,line,language,sink,label,cwe,evidence` (plus `test_name` in the OWASP file).
- `file` is relative to `external/<repo>/`.
- `line` is the 1-based line that holds the sink method name. For multi-line calls this is the line with `execute(` / `prepareStatement(` and so on, not the line with the SQL argument.
- `label` = 1 when attacker-controlled data reaches the SQL text through concatenation, formatting or interpolation (CWE-89). It is 0 when the SQL is constant or parameterized.
- `cwe` is the category under test (89) on every row, whatever the label. This matches how the OWASP CSV fills it.
- No row is marked `UNSURE:`.

## Totals

| Repo | Language | Sink rows | Vulnerable (1) | Safe (0) |
|---|---|---|---|---|
| vulpy (bad/ + good/) | Python (sqlite3) | 30 | 3 | 27 |
| &nbsp;&nbsp;vulpy bad/ | | 17 | 3 | 14 |
| &nbsp;&nbsp;vulpy good/ | | 13 | 0 | 13 |
| dvpwa | Python (aiohttp + aiopg/PostgreSQL) | 12 | 1 | 11 |
| pygoat | Python (Flask lab, sqlite3) | 3 | 1 | 2 |
| dvna | JavaScript (Node/Express + Sequelize) | 1 | 1 | 0 |
| **Real-world subtotal** | | **46** | **6** | **40** |
| OWASP Benchmark v1.2 (sqli) | Java | 504 | 272 (`true`) | 232 (`false`) |

## vulpy (fportantier/vulpy)
- Sinks: `sqlite3` `Cursor.execute` in `bad/` and `good/`: `db.py`, `db_init.py`, `libuser.py`, `libmfa.py`, `libposts.py`. Commented-out `execute` lines in `libmfa.py` (lines 42, 58, 76, 77) are not counted.
- Vulnerable (all in `bad/libuser.py`):
  - line 12: `str.format()` login query. Allows authentication bypass; reached from the login form and from API keygen.
  - line 25: `%` formatting in the user-create INSERT.
  - line 53: `str.format()` in the password-change UPDATE. The `username` comes from an unsigned base64 JSON cookie (`bad/libsession.py`), so it is attacker-controlled too.
- Patterns: `str.format()` and `%` formatting. Safe sinks use `?` placeholders. `good/` replaces the `str.format()` login with a parameterized query plus scrypt hashing.
- Latent cases (label 0, worth a manual look): `bad/db.py:19`, `bad/db_init.py:20` and `good/libuser.py:61` use the same unsafe `%` formatting, but only hardcoded seed data reaches them. `good/libuser.py:61` (`user_create`) is reachable only from `db_init.py`. A purely syntactic detector will flag these. Under a taint-based definition they are false positives.
- Hard negatives: in `bad/libmfa.py`, attacker-controlled session usernames go into parameterized queries.

## dvpwa (anxolerd/dvpwa)
- Sinks: 12 `aiopg` `await cur.execute(...)` calls in `sqli/dao/*.py`. The SQL files in `migrations/` are excluded.
- Vulnerable: `sqli/dao/student.py:45`. `Student.create` builds `"... VALUES ('%(name)s')" % {'name': name}` with Python `%` dict formatting, then calls `cur.execute(q)` with no params. `name` is `data['name']` from the POST `/students` form.
- Hard negatives: the other 11 sinks use psycopg-style `%s` / `%(name)s` placeholders with a params tuple or dict. These look textually very close to the vulnerable `%(name)s` formatting. The only difference is whether Python's `%` operator runs before `execute`, which makes this a good stress test for token-level ML models.
- Oddities: `Course.get_many` calls `cur.execute(q, **params)` (kwargs, which is likely a bug). Both `get_many` methods append the constant `' LIMIT + %(limit)s '`. Still parameterized, so label 0.

## pygoat (adeyosemanputra/pygoat)
- At this commit the Django app has no raw SQL sinks: no `.raw()`, `.extra()`, `RawSQL` or `connection.cursor().execute` in `introduction/`, `challenge/` or `scoring/`. The `introduction.views.sql` view only renders a template. The SQL-injection lab now lives in a separate Flask app, `dockerized_labs/sql_injection_lab/app.py`.
- Sinks (3, sqlite3):
  - line 16: constant DDL.
  - line 25: parameterized seed INSERT.
  - line 57: **vulnerable**. An f-string login query built from `request.form` `username`/`password`.
- Patterns: f-string interpolation.
- Excluded: SQLAlchemy ORM model use in other dockerized labs (no raw SQL), and vulnerable-code snippets in HTML templates and READMEs (`secure-fix.html`, `business_logic_lab/templates/solution.html`). Those are documentation, not executable sinks.

## dvna (appsecco/dvna)
- Sinks: 1 raw-SQL sink, `core/appHandler.js:11` `db.sequelize.query(query, {model: db.User})`. `query` is built by `+` concatenation of `req.body.login`, so the label is 1.
- Patterns: JavaScript string concatenation (no template literals in this repo).
- Excluded: Sequelize ORM calls (`findAll`/`find`/`findOne` with `where`) are not counted as raw-SQL sinks. Sequelize binds those values. One is a notable hard-negative candidate if ORM calls are ever added: `productSearch` (`appHandler.js:59-62`) builds `'%' + req.body.name + '%'` inside `[Op.like]`. It looks like concatenation but is bound as a value.

## OWASP Benchmark v1.2 (sqli category)
- 504 test cases: **272 true** (real vulnerability) and **232 false**. All are CWE-89. Labels are copied from `expectedresults-1.2.csv` (`real vulnerability` column), not from my own judgment.
- Each test file has exactly one SQL-string sink after commented-out lines are skipped. For example, the `queryForLong`/`queryForInt` calls in `BenchmarkTest00025` and similar files sit in `//` comments and were skipped.
- Sinks found by a scripted scan:

| Sink | true | false |
|---|---|---|
| Connection.prepareStatement | 49 | 48 |
| Connection.prepareCall | 31 | 26 |
| Statement.execute | 38 | 33 |
| Statement.executeUpdate | 42 | 28 |
| Statement.executeQuery | 6 | 7 |
| Statement.addBatch | 11 | 13 |
| JdbcTemplate.queryForObject | 24 | 28 |
| JdbcTemplate.batchUpdate | 20 | 19 |
| JdbcTemplate.queryForList | 10 | 9 |
| JdbcTemplate.query | 11 | 5 |
| JdbcTemplate.execute | 8 | 8 |
| JdbcTemplate.queryForMap | 11 | 4 |
| JdbcTemplate.queryForRowSet | 11 | 4 |

- Patterns:
  - Every case builds `sql` by Java string concatenation (`"..." + bar + "..."`).
  - The 97 `prepareStatement` cases mix a `?` placeholder (USERNAME) with a concatenated value (PASSWORD).
  - The `prepareCall` cases build `"{call " + bar + "}"`, which is identifier/procedure-name injection.
- What decides true vs false is the data flow before the sink, not the sink line. In `false` cases the taint is killed by a constant-condition ternary/if, a `switch` on a constant, list add/remove/get, a HashMap put/get of a different key, a static value fed to a reflective helper, or `SeparateClassRequest.getTheValue()` (returns a constant). `true` cases use the same constructs with the tainted branch kept. A model that sees only the sink line or the SQL string cannot separate the two classes.
- Sources: `getParameterValues`, `getQueryString`, `getParameter`, `getParameterMap`, cookies, `getHeader(s)`, `SeparateClassRequest.getTheParameter`.
- The `evidence` text is template-generated. It names the source API, any propagation construct found in the file, and the official expected result. It is not a hand-written trace per case. The detected propagation construct may sit in a helper or inner class rather than on the live path.

## Limitations
- The real-world set is small (46 sinks, 6 vulnerable) and imbalanced. Report per-repo results and do not over-read aggregate precision/recall.
- No second-order SQLi exists in these four repos: stored values (vulpy posts, dvpwa student names) are read back only through parameterized queries. There is also no ORDER BY / identifier injection outside OWASP's `{call ...}` cases, and no JS template-literal SQL.
- ORM query-builder calls (Django ORM, SQLAlchemy ORM, Sequelize `find*`) are deliberately excluded. The corpus measures raw-SQL sinks only.
- All four apps are teaching apps with deliberately obvious flaws. They are less varied than production code.
- Clones are shallow, at the commits listed in `external/SOURCES.md`. Line numbers are tied to those commits.
