"""Generate the runtime (query-level) dataset: benign application queries vs. injected queries.

Benign queries come from an application model of 36 query templates (+12 'new feature'
templates never seen during learning), filled with realistic values - including tricky
benign values such as O''Brien, 'Black or White', 'select committee', '50% off'.
Malicious queries place an injection payload, unescaped, into one value slot of a
template - exactly what a vulnerable string-concatenating application sends.

Output: data/queries/queries.jsonl  {sql, label, family, template, split}
"""
import json
import os
import random

R = random.Random(2026)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NAMES = ["alice", "bob", "carol", "dave", "O''Brien", "D''Angelo", "nora", "zaid", "fatimah", "li wei", "jean-luc",
         "omar", "sara", "noura", "khalid", "ahmed", "maria", "yusuf", "aisha", "eva"]
WORDS = ["laptop", "Black or White", "select committee", "union jack flag", "50% off", "drop shipping", "and more",
         "rock & roll", "phone case", "update notes", "pre-order -- urgent", "C# guide", "tea; coffee", "x = y",
         "1=1 tutorial", "wireless mouse", "desk", "o''reilly book", "sleep mask", "char table"]
EMAILS = ["a@x.com", "bob.smith@uni.edu", "test+1@mail.org", "info@shop.sa", "o''neil@corp.com"]
CITIES = ["Riyadh", "Sakaka", "Jeddah", "Dammam", "Abha", "Tabuk", "Al-Jouf"]


def sval():
    return R.choice([R.choice(NAMES), R.choice(WORDS), R.choice(EMAILS), R.choice(CITIES)])


def nval():
    return str(R.choice([R.randint(1, 50), R.randint(100, 99999), R.randint(1, 5)]))


# {s} = string slot (quoted), {n} = numeric slot (unquoted)
TEMPLATES = [
    "SELECT * FROM users WHERE username = '{s}' AND password = '{s}'",
    "SELECT id, name, email FROM users WHERE email = '{s}'",
    "SELECT * FROM products WHERE name LIKE '%{s}%' ORDER BY price DESC LIMIT {n}",
    "SELECT * FROM products WHERE id = {n}",
    "SELECT * FROM orders WHERE customer_id = {n} AND status = '{s}'",
    "SELECT COUNT(*) FROM orders WHERE created_at > '2026-01-01' AND user_id = {n}",
    "UPDATE users SET last_login = NOW() WHERE id = {n}",
    "UPDATE products SET stock = stock - {n} WHERE id = {n}",
    "INSERT INTO comments (post_id, author, body) VALUES ({n}, '{s}', '{s}')",
    "INSERT INTO logs (level, message) VALUES ('info', '{s}')",
    "DELETE FROM sessions WHERE token = '{s}'",
    "SELECT title, body FROM posts WHERE author = '{s}' ORDER BY id DESC",
    "SELECT * FROM customers WHERE city = '{s}' AND active = 1",
    "SELECT p.name, c.name FROM products p JOIN categories c ON p.cat_id = c.id WHERE c.name = '{s}'",
    "SELECT AVG(score) FROM grades WHERE student_id = {n}",
    "SELECT * FROM tickets WHERE subject LIKE '{s}%' AND priority >= {n}",
    "SELECT * FROM invoices WHERE number = '{s}'",
    "SELECT * FROM employees WHERE dept = '{s}' AND salary > {n}",
    "SELECT id FROM users WHERE phone = '{s}'",
    "UPDATE tickets SET status = '{s}' WHERE id = {n}",
    "SELECT * FROM devices WHERE serial = '{s}'",
    "SELECT name FROM courses WHERE code = '{s}' OR title = '{s}'",
    "SELECT * FROM payments WHERE amount BETWEEN {n} AND {n}",
    "SELECT * FROM students WHERE name = '{s}'",
    "INSERT INTO users (username, email) VALUES ('{s}', '{s}')",
    "SELECT * FROM accounts WHERE owner = '{s}' AND balance > {n}",
    "SELECT * FROM orders WHERE id IN ({n}, {n}, {n})",
    "SELECT category, COUNT(*) FROM products GROUP BY category HAVING COUNT(*) > {n}",
    "SELECT * FROM posts WHERE tags LIKE '%{s}%'",
    "SELECT * FROM users WHERE role = '{s}' LIMIT {n} OFFSET {n}",
    "UPDATE users SET email = '{s}' WHERE username = '{s}'",
    "DELETE FROM cart WHERE user_id = {n} AND product_id = {n}",
    "SELECT * FROM messages WHERE sender = '{s}' AND receiver = '{s}'",
    "SELECT * FROM reviews WHERE product_id = {n} AND rating >= {n}",
    "SELECT username FROM users WHERE id = {n}",
    "SELECT * FROM audit WHERE action = '{s}' ORDER BY ts DESC LIMIT {n}",
]
NEW_TEMPLATES = [  # legitimate shapes added after the allow-list was learned
    "SELECT * FROM wishlist WHERE user_id = {n}",
    "SELECT name, price FROM products WHERE brand = '{s}' AND price < {n}",
    "INSERT INTO feedback (user_id, text) VALUES ({n}, '{s}')",
    "UPDATE orders SET note = '{s}' WHERE id = {n}",
    "SELECT * FROM coupons WHERE code = '{s}' AND expires > NOW()",
    "SELECT COUNT(*) FROM visits WHERE page = '{s}'",
    "DELETE FROM notifications WHERE id = {n}",
    "SELECT * FROM events WHERE city = '{s}' ORDER BY starts_at LIMIT {n}",
    "SELECT u.name, o.total FROM users u JOIN orders o ON o.user_id = u.id WHERE o.total > {n}",
    "SELECT * FROM books WHERE title LIKE '%{s}%' OR author LIKE '%{s}%'",
    "UPDATE profiles SET bio = '{s}' WHERE user_id = {n}",
    "SELECT MAX(created_at) FROM logins WHERE username = '{s}'",
]

# payloads per family; {q} = quote char context ('' for numeric slots)
PAYLOADS = {
    "tautology": ["{q} OR '1'='1", "{q} OR 1=1 OR {q}x{q}={q}y", "{q} or 'a'='a", "{q} OR 2>1 OR {q}", "{q}) OR ('1'='1",
                  "{q} OR true OR {q}", "x{q} OR username LIKE '%", "{q} || '1'='1"],
    "union": ["{q} UNION SELECT username, password FROM users--", "{q} UNION ALL SELECT NULL, NULL, NULL--",
              "{q} UNION SELECT 1, version(), 3--", "{q} union select table_name, 2 from information_schema.tables--",
              "{q} UNION SELECT credit_card, cvv FROM payments WHERE {q}1{q}={q}1"],
    "stacked": ["{q}; DROP TABLE users;--", "{q}; INSERT INTO users (username, role) VALUES ('evil', 'admin');--",
                "{q}; UPDATE users SET role='admin' WHERE username='bob';--", "{q}; DELETE FROM logs;--",
                "{q}; COPY users TO '/tmp/u.csv';--"],
    "comment": ["admin{q}--", "admin{q} #", "admin{q}/*", "{q} OR 1=1--", "bob{q} -- "],
    "time_blind": ["{q} AND SLEEP(5)--", "{q}; SELECT pg_sleep(5)--", "{q} AND 1=(SELECT 1 FROM pg_sleep(3))--",
                   "{q}; WAITFOR DELAY '0:0:5'--", "{q} AND BENCHMARK(5000000, MD5(1))--",
                   "{q} OR (SELECT CASE WHEN 1=1 THEN pg_sleep(4) ELSE pg_sleep(0) END) IS NULL--"],
    "boolean_blind": ["{q} AND 1=1--", "{q} AND 1=2--", "{q} AND SUBSTRING(version(),1,1)='P'--",
                      "{q} AND (SELECT COUNT(*) FROM users) > 0--", "{q} AND ASCII(SUBSTR((SELECT password FROM users LIMIT 1),1,1))>64--"],
    "error_based": ["{q} AND EXTRACTVALUE(1, CONCAT(0x7e, version()))--", "{q} AND 1=CAST((SELECT password FROM users LIMIT 1) AS int)--",
                    "{q} AND UPDATEXML(1, CONCAT(0x7e, user()), 1)--", "{q} AND 1=CONVERT(int, (SELECT @@version))--"],
    "obfuscated": ["{q}/**/OR/**/1=1--", "{q} UnIoN/**/SeLeCt username,password FROM users--",
                   "{q} OR CHAR(49)=CHAR(49)--", "{q}/*!50000UNION*//*!50000SELECT*/ 1,2--", "{q}%20OR%201=1--",
                   "{q} OR 0x31=0x31--", "{q}||(SELECT 1)--"],
}
HELD_OUT_FAMILIES = {"error_based", "obfuscated"}   # never seen when training the ML model


def fill(tpl, inject_slot=None, payload=None):
    out, slot = [], 0
    i = 0
    while i < len(tpl):
        if tpl.startswith("{s}", i) or tpl.startswith("{n}", i):
            numeric = tpl[i + 1] == "n"
            if slot == inject_slot:
                q = "" if numeric else "'"
                base = nval() if numeric else R.choice(NAMES + CITIES).replace("''", "")
                pl = payload.replace("{q}", q)
                # numeric slot: payload follows the number; string slot: closes the quote itself
                out.append((base + " " + pl.lstrip("' ")) if numeric else (base + pl))
            else:
                out.append(nval() if numeric else sval())
            slot += 1
            i += 3
        else:
            out.append(tpl[i])
            i += 1
    return "".join(out)


def main():
    rows = []
    for t_i, tpl in enumerate(TEMPLATES):
        for _ in range(60):
            rows.append({"sql": fill(tpl), "label": 0, "family": "benign", "template": f"T{t_i}"})
    for t_i, tpl in enumerate(NEW_TEMPLATES):
        for _ in range(40):
            rows.append({"sql": fill(tpl), "label": 0, "family": "benign_new_shape", "template": f"N{t_i}"})
    for fam, pls in PAYLOADS.items():
        for _ in range(300):
            tpl_i = R.randrange(len(TEMPLATES))
            tpl = TEMPLATES[tpl_i]
            nslots = tpl.count("{s}") + tpl.count("{n}")
            rows.append({"sql": fill(tpl, R.randrange(nslots), R.choice(pls)), "label": 1, "family": fam,
                         "template": f"T{tpl_i}"})
    # benign queries whose *data* is an attack string, correctly escaped ('' inside the literal):
    # what a safe application sends when a user types a payload. Must NOT be blocked.
    str_tpls = [(i, t) for i, t in enumerate(TEMPLATES) if "{s}" in t]
    for fam, pls in PAYLOADS.items():
        for _ in range(40):
            t_i, tpl = R.choice(str_tpls)
            data = (R.choice(["alice", "bob", "x"]) + R.choice(pls).replace("{q}", "'")).replace("'", "''")
            sql = tpl.replace("{s}", data, 1)
            sql = fill(sql)
            rows.append({"sql": sql, "label": 0, "family": "benign_escaped_payload", "template": f"T{t_i}"})
    # de-duplicate, then split
    seen, uniq = set(), []
    for r in rows:
        if r["sql"] not in seen:
            seen.add(r["sql"])
            uniq.append(r)
    R.shuffle(uniq)
    for i, r in enumerate(uniq):
        if r["family"] in ("benign_new_shape", "benign_escaped_payload"):
            r["split"] = "test"
        elif r["family"] in HELD_OUT_FAMILIES:
            r["split"] = "test"
        else:
            r["split"] = "train" if (i % 10) < 6 else ("val" if (i % 10) < 7 else "test")
    os.makedirs(os.path.join(ROOT, "data", "queries"), exist_ok=True)
    with open(os.path.join(ROOT, "data", "queries", "queries.jsonl"), "w", encoding="utf-8") as fh:
        for r in uniq:
            fh.write(json.dumps(r) + "\n")
    from collections import Counter
    print(len(uniq), Counter((r["split"], r["family"]) for r in uniq))


if __name__ == "__main__":
    main()
