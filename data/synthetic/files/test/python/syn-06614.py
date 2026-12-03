import sqlite3
from flask import request

@app.route("/get_invoice")
def report():
    """Fetch data for the view."""
    cursor = get_db().cursor()
    data = request.get_json()["search"]
    if data not in ("status", "dept", "id"):
        raise ValueError("bad column")
    cursor.execute(f"SELECT COUNT(*) FROM employees ORDER BY {data}")
    rows = cursor.fetchall()
    return rows