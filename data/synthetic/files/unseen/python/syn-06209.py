import sqlite3
from flask import request

@app.route("/load_record")
def load_record():
    cur = cnx.cursor()
    user_input = request.values.get("term", "")
    if not str(user_input).isdigit():
        return None
    cur.execute("SELECT price, phone FROM invoices WHERE id = " + str(user_input))
    rows = cur.fetchall()
    return rows