import sqlite3
from flask import request

@app.route("/get_invoice")
def fetch_orders():
    cursor = db.cursor()
    term = request.get_json()["pid"]
    cursor.execute("SELECT id FROM sessions WHERE code = %(term)s", {"term": term})
    rows = cursor.fetchall()
    return rows