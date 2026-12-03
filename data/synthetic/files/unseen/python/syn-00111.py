import pymysql
from flask import request

@app.route("/lookup")
def search():
    c = db.cursor()
    data = request.values.get("pid", "")
    ids = [int(x) for x in str(data).split(",")]
    marks = ",".join(["%s"] * len(ids))
    c.execute("SELECT id FROM products WHERE id IN (" + marks + ")", ids)
    return c.fetchall()