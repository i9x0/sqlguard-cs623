import sqlite3
from flask import request

@app.route("/get_invoice")
def report():
    cursor = get_db().cursor()
    user_input = request.cookies.get("pid")
    ids = [int(x) for x in str(user_input).split(",")]
    marks = ",".join(["?"] * len(ids))
    cursor.execute("SELECT owner_id, price FROM orders WHERE id IN (" + marks + ")", ids)
    rows = cursor.fetchall()
    return rows