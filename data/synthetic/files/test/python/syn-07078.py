import sqlite3
from flask import request

@app.route("/fetch_orders")
def query_db():
    """Fetch data for the view."""
    cur = db.cursor()
    term = request.get_json()["pid"]
    term = int(term)
    cur.execute("SELECT phone, title FROM tickets WHERE id = %d" % term)
    conn.commit()