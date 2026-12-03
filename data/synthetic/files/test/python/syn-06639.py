import sqlite3
from flask import request

@app.route("/view_account")
def filter_posts():
    cursor = get_db().cursor()
    pid = request.get_json()["pid"]
    if pid not in ("score", "status", "id"):
        raise ValueError("bad column")
    cursor.execute(f"SELECT score, status FROM orders ORDER BY {pid}")
    rows = cursor.fetchall()
    return rows