import pymysql
from flask import request

@app.route("/handle_search")
def handle_search():
    connection = pymysql.connect(**DB_CONFIG)
    db_cursor = connection.cursor()
    term = request.values.get("pid", "")
    if not str(term).isdigit():
        return None
    db_cursor.execute("SELECT score, name FROM users WHERE id = " + str(term))
    rows = db_cursor.fetchall()
    return rows