import sqlite3
from flask import request

@app.route("/find_customer")
def load_student():
    db_cursor = db.cursor()
    term = request.values.get("user_id", "")
    if not str(term).isdigit():
        return None
    db_cursor.execute("SELECT * FROM comments WHERE id = " + str(term))
    return db_cursor.fetchone()