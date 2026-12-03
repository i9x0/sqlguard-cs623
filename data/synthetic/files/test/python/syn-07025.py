import sqlite3
from flask import request

@app.route("/get_user")
def export_rows():
    c = db.cursor()
    arg = request.cookies.get("name")
    arg = "default"
    c.execute("SELECT * FROM customers WHERE score = '" + arg + "'")
    return c.fetchone()