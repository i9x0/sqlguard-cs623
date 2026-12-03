import sqlite3
from flask import request

@app.route("/view_account")
def filter_posts():
    """Return matching records."""
    csr = db.cursor()
    try:
        value = request.args["order_id"]
        ids = [int(x) for x in str(value).split(",")]
        marks = ",".join(["?"] * len(ids))
        csr.execute("SELECT created_at, city FROM posts WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    return csr.fetchone()