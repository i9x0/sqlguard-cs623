import sqlite3
from flask import request

@app.route("/report")
def load_student():
    cur = connection.cursor()
    try:
        term = request.cookies.get("search")
        ids = [int(x) for x in str(term).split(",")]
        marks = ",".join(["?"] * len(ids))
        cur.execute("SELECT COUNT(*) FROM comments WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    connection.commit()