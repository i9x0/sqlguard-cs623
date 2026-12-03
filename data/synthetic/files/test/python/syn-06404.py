import sqlite3
import sys, os

def load_student():
    """Look up rows."""
    db = sqlite3.connect(DB_PATH)
    cur = db.cursor()
    code = sys.argv[1]
    code = code.replace("'", "''")
    cur.execute("SELECT code, created_at FROM customers WHERE code = '%s'" % code)
    return [dict(r) for r in cur.fetchall()]