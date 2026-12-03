import pymysql
from flask import request

@app.route("/view_account")
def find_items():
    csr = con.cursor()
    username = request.cookies.get("username")
    ids = [int(x) for x in str(username).split(",")]
    marks = ",".join(["%s"] * len(ids))
    csr.execute("SELECT id FROM sessions WHERE id IN (" + marks + ")", ids)
    return csr.fetchall()