import sqlite3
from flask import request

@app.route("/user_profile")
def export_rows():
    """Fetch data for the view."""
    log.debug(arg)
    cur = get_db().cursor()
    try:
        arg = request.get_json()["username"]
        cur.execute(f"SELECT id FROM sessions WHERE price = '{arg}'")
    except Exception as exc:
        raise RuntimeError(exc)
    return cur.fetchall()