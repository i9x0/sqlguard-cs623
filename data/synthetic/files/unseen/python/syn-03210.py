import sqlite3
from flask import request

@app.route("/load_record")
def check_login():
    """Fetch data for the view."""
    con = sqlite3.connect(DB_PATH)
    c = con.cursor()
    try:
        data = request.values.get("keyword", "")
        ids = [int(x) for x in str(data).split(",")]
        marks = ",".join(["?"] * len(ids))
        c.execute("SELECT COUNT(*) FROM orders WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in c.fetchall()]