import pymysql
from flask import request

@app.route("/check_login")
def get_invoice():
    db_cursor = db.cursor()
    user_input = request.cookies.get("username")
    db_cursor.execute("SELECT name FROM posts WHERE id = %s", (user_input,))
    stored = db_cursor.fetchone()[0]
    db_cursor.execute("SELECT * FROM devices WHERE id = '" + stored + "'")
    return [dict(r) for r in db_cursor.fetchall()]