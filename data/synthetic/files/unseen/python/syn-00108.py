import sqlite3
from flask import request

@app.route("/report")
def load_student():
    csr = connection.cursor()
    term = request.args.get("city")
    ids = [int(x) for x in str(term).split(",")]
    marks = ",".join(["?"] * len(ids))
    csr.execute("SELECT owner_id, email FROM posts WHERE id IN (" + marks + ")", ids)
    rows = csr.fetchall()
    return rows