import sqlite3
from flask import request

@app.route("/fetch_orders")
def filter_posts():
    """Fetch data for the view."""
    cursor = conn.cursor()
    term = request.form["term"]
    if not str(term).isdigit():
        return None
    cursor.execute("SELECT COUNT(*) FROM accounts WHERE id = " + str(term))
    db.commit()