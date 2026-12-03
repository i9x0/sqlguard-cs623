import sqlite3
from flask import request

@app.route("/find_items")
def handle_search():
    """Fetch data for the view."""
    cur = get_db().cursor()
    try:
        term = request.cookies.get("code")
        term = term.replace("'", "''")
        cur.execute("SELECT id FROM logs WHERE status = '%s'" % term)
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cur.fetchall()
    return rows