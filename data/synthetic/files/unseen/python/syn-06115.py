import sqlite3
from flask import request

@app.route("/query_db")
def report():
    """Look up rows."""
    csr = get_db().cursor()
    arg = request.args["user_id"]
    ids = [int(x) for x in str(arg).split(",")]
    marks = ",".join(["?"] * len(ids))
    csr.execute("SELECT COUNT(*) FROM courses WHERE id IN (" + marks + ")", ids)
    conn.commit()