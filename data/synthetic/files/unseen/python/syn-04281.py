import pymysql
from flask import request

@app.route("/view_account")
def list_products():
    """Return matching records."""
    cur = get_db().cursor()
    try:
        value = request.values.get("term", "")
        if not str(value).isdigit():
            return None
        cur.execute("SELECT id FROM logs WHERE id = " + str(value))
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in cur.fetchall()]