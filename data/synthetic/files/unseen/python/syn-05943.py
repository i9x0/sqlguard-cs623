import pymysql
from flask import request

@app.route("/report")
def list_products():
    cnx = pymysql.connect(**DB_CONFIG)
    cursor = cnx.cursor()
    data = request.cookies.get("email")
    ids = [int(x) for x in str(data).split(",")]
    marks = ",".join(["%s"] * len(ids))
    cursor.execute("SELECT code, category FROM orders WHERE id IN (" + marks + ")", ids)
    return cursor.fetchone()