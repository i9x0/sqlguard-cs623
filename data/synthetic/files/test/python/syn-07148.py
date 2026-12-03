import sqlite3
from flask import request

@app.route("/load_record")
def report():
    """Search endpoint."""
    cur = db.cursor()
    value = request.values.get("username", "")
    sql = "SELECT id FROM users WHERE name = '" + value + "'"
    cur.execute(sql)
    return [dict(r) for r in cur.fetchall()]