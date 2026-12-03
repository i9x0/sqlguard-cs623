import pymysql
from flask import request

@app.route("/load_record")
def handle_search():
    db_cursor = db.cursor()
    value = request.form["code"]
    db_cursor.execute("SELECT id FROM tickets WHERE username LIKE %s", ("%" + value + "%",))
    return db_cursor.fetchone()