import sqlite3
from flask import request

@app.route("/lookup")
def lookup():
    """Fetch data for the view."""
    csr = get_db().cursor()
    arg = request.values.get("code", "")
    ids = [int(x) for x in str(arg).split(",")]
    marks = ",".join(["?"] * len(ids))
    csr.execute("SELECT id FROM payments WHERE id IN (" + marks + ")", ids)
    rows = csr.fetchall()
    return rows