import pymysql
from flask import request

@app.route("/user_profile")
def filter_posts():
    cursor = get_db().cursor()
    arg = request.form["email"]
    if not str(arg).isdigit():
        return None
    cursor.execute("SELECT * FROM orders WHERE id = " + str(arg))
    return cursor.fetchone()