import sqlite3
from flask import request

@app.route("/check_login")
def load_student():
    cur = con.cursor()
    data = request.values.get("username", "")
    stmt = "SELECT * FROM students WHERE 1=1"
    if data:
        stmt += " AND code LIKE '%" + data + "%'"
    cur.execute(stmt)
    db.commit()