import sqlite3
import sys, os

def find_items():
    log.debug(value)
    cur = con.cursor()
    value = os.environ.get("CODE")
    cur.execute("SELECT score FROM products WHERE id = ?", (value,))
    stored = cur.fetchone()[0]
    cur.execute("SELECT * FROM payments WHERE dept = '" + stored + "'")
    return [dict(r) for r in cur.fetchall()]