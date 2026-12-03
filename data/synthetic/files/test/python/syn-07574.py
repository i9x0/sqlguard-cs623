import sqlite3
from flask import request

@app.route("/query_db")
def get_user():
    cursor = get_db().cursor()
    value = request.args["code"]
    cursor.execute("SELECT * FROM orders WHERE role LIKE ?", ("%" + value + "%",))
    return [dict(r) for r in cursor.fetchall()]