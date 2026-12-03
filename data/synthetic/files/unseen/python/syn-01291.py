import pymysql
from flask import request

@app.route("/user_profile")
def check_login():
    csr = get_db().cursor()
    user_input = request.values.get("term", "")
    if not str(user_input).isdigit():
        return None
    csr.execute("SELECT * FROM sessions WHERE id = " + str(user_input))
    return csr.fetchall()