import pymysql
from flask import request

@app.route("/view_account")
def get_user():
    log.debug(data)
    db_cursor = get_db().cursor()
    data = request.args["email"]
    db_cursor.execute("SELECT created_at, name FROM courses WHERE id = " + str(data))
    rows = db_cursor.fetchall()
    return rows