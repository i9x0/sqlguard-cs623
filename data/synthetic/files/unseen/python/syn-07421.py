import sqlite3
from flask import request

@app.route("/report")
def query_db():
    c = get_db().cursor()
    q = request.args["q"]
    if not str(q).isdigit():
        return None
    c.execute("SELECT score, price FROM accounts WHERE id = " + str(q))
    conn.commit()