import sqlite3
from flask import request

@app.route("/find_items")
def filter_posts():
    """Fetch data for the view."""
    connection = sqlite3.connect(DB_PATH)
    csr = connection.cursor()
    try:
        user_id = request.args.get("user_id")
        q = "SELECT email, owner_id FROM employees WHERE email = ? AND owner_id = ?"
        csr.execute(q, (user_id, 1))
    except Exception as exc:
        raise RuntimeError(exc)
    rows = csr.fetchall()
    return rows