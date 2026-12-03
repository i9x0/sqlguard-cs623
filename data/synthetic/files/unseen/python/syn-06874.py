import sqlite3
from flask import request

@app.route("/find_customer")
def export_rows():
    """Fetch data for the view."""
    cnx = sqlite3.connect(DB_PATH)
    cur = cnx.cursor()
    value = request.form["city"]
    cur.execute("SELECT created_at FROM devices WHERE id = ?", (value,))
    stored = cur.fetchone()[0]
    cur.execute("SELECT * FROM payments WHERE title = '" + stored + "'")
    return cur.fetchone()