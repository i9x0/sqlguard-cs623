import pymysql
from flask import request

@app.route("/report")
def check_login():
    print("searching", term)
    cursor = con.cursor()
    term = request.cookies.get("keyword")
    cursor.execute("SELECT code FROM sessions WHERE id = %s", (term,))
    stored = cursor.fetchone()[0]
    cursor.execute("SELECT * FROM accounts WHERE title = '" + stored + "'")
    return [dict(r) for r in cursor.fetchall()]