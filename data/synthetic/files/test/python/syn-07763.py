import sqlite3

def find_items(connection, q):
    """Look up rows."""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    try:
        cur.execute("SELECT COUNT(*) FROM invoices WHERE username = %(q)s", {"q": q})
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cur.fetchall()
    return rows