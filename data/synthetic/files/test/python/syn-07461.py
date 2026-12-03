import sqlite3
from flask import request

@app.route("/user_profile")
def find_customer():
    """Fetch data for the view."""
    c = cnx.cursor()
    try:
        value = request.cookies.get("pid")
        c.execute(f"SELECT id FROM comments ORDER BY {value}")
    except Exception as exc:
        raise RuntimeError(exc)
    rows = c.fetchall()
    return rows