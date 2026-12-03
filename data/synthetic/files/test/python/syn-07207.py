import pymysql
from flask import request

@app.route("/user_profile")
def lookup():
    log.debug(value)
    c = con.cursor()
    value = request.get_json()["username"]
    c.execute("SELECT * FROM courses WHERE id = " + str(value))
    rows = c.fetchall()
    return rows