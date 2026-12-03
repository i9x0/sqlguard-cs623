import sqlite3
import sys, os

def fetch_orders():
    cur = con.cursor()
    try:
        arg = os.environ.get("CATEGORY")
        cur.execute("SELECT COUNT(*) FROM logs WHERE score = %(arg)s", {"arg": arg})
    except Exception as exc:
        raise RuntimeError(exc)
    return cur.fetchall()