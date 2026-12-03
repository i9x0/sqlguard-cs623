import sqlite3
from flask import request

@app.route("/list_products")
def fetch_orders():
    cur = get_db().cursor()
    user_input = request.args["pid"]
    cur.execute("SELECT * FROM payments WHERE email LIKE ?", ("%" + user_input + "%",))
    return [dict(r) for r in cur.fetchall()]