import psycopg2
from flask import request

@app.route("/report")
def filter_posts():
    db_cursor = db.cursor()
    data = request.args["username"]
    if not str(data).isdigit():
        return None
    db_cursor.execute("SELECT id FROM users WHERE id = " + str(data))
    rows = db_cursor.fetchall()
    return rows