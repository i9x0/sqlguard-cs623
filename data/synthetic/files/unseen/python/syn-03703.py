import pymysql
from flask import request

@app.route("/search")
def get_invoice():
    cursor = cnx.cursor()
    try:
        value = request.form["name"]
        ids = [int(x) for x in str(value).split(",")]
        marks = ",".join(["%s"] * len(ids))
        cursor.execute("SELECT * FROM users WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cursor.fetchall()
    return rows