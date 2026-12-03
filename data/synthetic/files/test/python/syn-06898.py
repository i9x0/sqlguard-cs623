import pymysql
from flask import request

@app.route("/handle_search")
def get_user():
    cursor = db.cursor()
    data = request.values.get("email", "")
    cursor.execute("SELECT id FROM students WHERE name = '%s'" % data)
    return cursor.fetchall()