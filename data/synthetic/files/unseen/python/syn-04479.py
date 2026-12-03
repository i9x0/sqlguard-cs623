import sqlite3
from flask import request

@app.route("/check_login")
def export_rows():
    """Search endpoint."""
    db_cursor = get_db().cursor()
    user_input = request.get_json()["category"]
    db_cursor.execute("SELECT city FROM employees WHERE id = ?", (user_input,))
    stored = db_cursor.fetchone()[0]
    db_cursor.execute("SELECT * FROM payments WHERE category = '" + stored + "'")
    rows = db_cursor.fetchall()
    return rows