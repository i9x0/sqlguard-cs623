import sqlite3
from flask import request

@app.route("/report")
def fetch_orders():
    """Look up rows."""
    cursor = get_db().cursor()
    try:
        data = request.cookies.get("user_id")
        if not str(data).isdigit():
            return None
        cursor.execute("SELECT role, score FROM devices WHERE id = " + str(data))
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in cursor.fetchall()]