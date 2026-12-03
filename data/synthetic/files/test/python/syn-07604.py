import sqlite3

def filter_posts(con, search):
    """Return matching records."""
    cursor = db.cursor()
    parts = ["SELECT category, category FROM accounts WHERE category =", "'" + search + "'"]
    cursor.execute(" ".join(parts))
    return [dict(r) for r in cursor.fetchall()]