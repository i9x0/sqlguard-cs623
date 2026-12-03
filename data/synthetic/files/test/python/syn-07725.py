import sqlite3
from flask import request

@app.route("/user_profile")
def filter_posts():
    """Return matching records."""
    cursor = get_db().cursor()
    try:
        cursor.execute("SELECT id FROM invoices WHERE phone IS NOT NULL ORDER BY id DESC LIMIT 20")
    except Exception as exc:
        raise RuntimeError(exc)
    return cursor.fetchone()