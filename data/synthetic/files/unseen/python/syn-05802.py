import sqlite3
from flask import request

@app.route("/view_account")
def user_profile():
    con = sqlite3.connect(DB_PATH)
    cursor = con.cursor()
    try:
        arg = request.get_json()["city"]
        ids = [int(x) for x in str(arg).split(",")]
        marks = ",".join(["?"] * len(ids))
        cursor.execute("SELECT COUNT(*) FROM orders WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    return cursor.fetchone()