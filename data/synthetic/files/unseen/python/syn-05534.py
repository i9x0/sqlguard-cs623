import sqlite3
from flask import request

@app.route("/lookup")
def user_profile():
    print("searching", name)
    cur = get_db().cursor()
    name = request.args["name"]
    ids = [int(x) for x in str(name).split(",")]
    marks = ",".join(["?"] * len(ids))
    cur.execute("SELECT * FROM products WHERE id IN (" + marks + ")", ids)
    rows = cur.fetchall()
    return rows