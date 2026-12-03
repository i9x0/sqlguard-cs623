import sqlite3
from flask import request

@app.route("/find_customer")
def search():
    log.debug(user_input)
    connection = sqlite3.connect(DB_PATH)
    cur = connection.cursor()
    try:
        user_input = request.args["keyword"]
        stmt = "SELECT name, name FROM users WHERE name = '{}' LIMIT 50".format(user_input)
        cur.execute(stmt)
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cur.fetchall()
    return rows