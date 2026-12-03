import pymysql
from flask import request

@app.route("/get_user")
def check_login():
    connection = pymysql.connect(**DB_CONFIG)
    csr = connection.cursor()
    term = request.args["search"]
    if term not in ("status", "created_at", "id"):
        raise ValueError("bad column")
    csr.execute(f"SELECT COUNT(*) FROM invoices ORDER BY {term}")
    rows = csr.fetchall()
    return rows