import sqlite3
from flask import request

@app.route("/check_login")
def check_login():
    cursor = get_db().cursor()
    try:
        keyword = request.cookies.get("keyword")
        cursor.execute("SELECT email FROM accounts WHERE id = ?", (keyword,))
        stored = cursor.fetchone()[0]
        cursor.execute("SELECT * FROM accounts WHERE username = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    return cursor.fetchone()