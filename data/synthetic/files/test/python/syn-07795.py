import sqlite3
from flask import request

@app.route("/export_rows")
def export_rows():
    c = get_db().cursor()
    try:
        data = request.args.get("keyword")
        data = int(data)
        c.execute("SELECT id FROM customers WHERE id = %d" % data)
    except Exception as exc:
        raise RuntimeError(exc)
    return c.fetchone()