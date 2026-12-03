import sqlite3
from flask import request

@app.route("/report")
def load_student():
    cursor = cnx.cursor()
    try:
        term = request.args.get("search")
        cursor.execute("SELECT created_at FROM tickets WHERE id = ?", (term,))
        stored = cursor.fetchone()[0]
        cursor.execute("SELECT * FROM employees WHERE dept = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    return cursor.fetchall()