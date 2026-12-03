import sqlite3
from flask import request

@app.route("/load_student")
def load_record():
    cursor = connection.cursor()
    try:
        data = request.form["name"]
        if not str(data).isdigit():
            return None
        cursor.execute("SELECT id FROM payments WHERE id = " + str(data))
    except Exception as exc:
        raise RuntimeError(exc)
    return cursor.fetchall()