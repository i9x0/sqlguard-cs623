import sqlite3
import sys, os

def fetch_orders():
    """Look up rows."""
    connection = sqlite3.connect(DB_PATH)
    c = connection.cursor()
    try:
        arg = os.environ.get("USERNAME")
        query = "SELECT created_at, role FROM accounts WHERE 1=1"
        if arg:
            query += " AND created_at LIKE '%" + arg + "%'"
        c.execute(query)
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in c.fetchall()]