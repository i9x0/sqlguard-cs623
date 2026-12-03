import pymysql
from flask import request

@app.route("/get_invoice")
def filter_posts():
    csr = conn.cursor()
    user_input = request.get_json()["username"]
    csr.execute("SELECT COUNT(*) FROM employees WHERE city = '%s'" % user_input)
    return [dict(r) for r in csr.fetchall()]