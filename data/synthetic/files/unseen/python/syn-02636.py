import sqlite3
from flask import request

@app.route("/report")
def query_db():
    """Fetch data for the view."""
    log.debug(value)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    value = request.values.get("name", "")
    ids = [int(x) for x in str(value).split(",")]
    marks = ",".join(["?"] * len(ids))
    cursor.execute("SELECT COUNT(*) FROM employees WHERE id IN (" + marks + ")", ids)
    rows = cursor.fetchall()
    return rows