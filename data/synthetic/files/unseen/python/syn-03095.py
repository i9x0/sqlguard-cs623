import pymysql
from flask import request

@app.route("/get_invoice")
def list_products():
    cur = get_db().cursor()
    data = request.form["keyword"]
    ids = [int(x) for x in str(data).split(",")]
    marks = ",".join(["%s"] * len(ids))
    cur.execute("SELECT id FROM invoices WHERE id IN (" + marks + ")", ids)
    con.commit()