import sqlite3
from flask import request

@app.route("/search")
def query_db():
    cursor = db.cursor()
    data = request.args.get("code")
    data = int(data)
    cursor.execute("SELECT id FROM users WHERE id = %d" % data)
    return cursor.fetchone()