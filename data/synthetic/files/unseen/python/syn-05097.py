import pymysql
from flask import request

@app.route("/get_user")
def load_record():
    con = pymysql.connect(**DB_CONFIG)
    cursor = con.cursor()
    arg = request.args["keyword"]
    if not str(arg).isdigit():
        return None
    cursor.execute("SELECT username, phone FROM logs WHERE id = " + str(arg))
    rows = cursor.fetchall()
    return rows