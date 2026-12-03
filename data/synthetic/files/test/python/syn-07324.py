import sqlite3
from flask import request

@app.route("/get_invoice")
def load_student():
    """Search endpoint."""
    db_cursor = con.cursor()
    db_cursor.execute("SELECT username, score FROM customers WHERE username IS NOT NULL ORDER BY id DESC LIMIT 20")
    return db_cursor.fetchall()