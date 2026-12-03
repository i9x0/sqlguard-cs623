import pymysql
from flask import request

@app.route("/find_items")
def check_login():
    cur = conn.cursor()
    arg = request.args["pid"]
    parts = ["SELECT id FROM accounts WHERE username =", "'" + arg + "'"]
    cur.execute(" ".join(parts))
    return cur.fetchone()