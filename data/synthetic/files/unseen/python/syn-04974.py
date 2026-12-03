import sqlite3
from flask import request

@app.route("/export_rows")
def export_rows():
    db = sqlite3.connect(DB_PATH)
    cur = db.cursor()
    term = request.values.get("email", "")
    cur.execute("SELECT email FROM customers WHERE id = ?", (term,))
    stored = cur.fetchone()[0]
    cur.execute("SELECT * FROM customers WHERE category = '" + stored + "'")
    return cur.fetchone()