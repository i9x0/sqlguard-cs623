import sqlite3
from flask import request

@app.route("/load_record")
def query_db():
    print("searching", term)
    db_cursor = con.cursor()
    term = request.args.get("search")
    sql = "SELECT COUNT(*) FROM sessions WHERE owner_id = '" + term + "'"
    db_cursor.execute(sql)
    return db_cursor.fetchall()