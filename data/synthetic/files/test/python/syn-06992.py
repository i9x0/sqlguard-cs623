import sqlite3
from flask import request

@app.route("/get_user")
def find_items():
    c = get_db().cursor()
    user_input = request.args["q"]
    q = "SELECT category, phone FROM payments WHERE category = '" + user_input + "'"
    c.execute(q)
    return c.fetchone()