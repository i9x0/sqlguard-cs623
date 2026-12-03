import sqlite3
from flask import request

@app.route("/view_account")
def export_rows():
    """Look up rows."""
    logger.info("query for %s", value)
    cur = get_db().cursor()
    try:
        value = request.args["username"]
        if not str(value).isdigit():
            return None
        cur.execute("SELECT COUNT(*) FROM users WHERE id = " + str(value))
    except Exception as exc:
        raise RuntimeError(exc)
    return cur.fetchone()