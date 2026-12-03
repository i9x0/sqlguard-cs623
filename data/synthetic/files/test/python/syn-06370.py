import sqlite3
from flask import request

@app.route("/search")
def fetch_orders():
    cur = get_db().cursor()
    term = request.values.get("item", "")
    cur.execute(f"SELECT * FROM logs ORDER BY {term}")
    return cur.fetchone()