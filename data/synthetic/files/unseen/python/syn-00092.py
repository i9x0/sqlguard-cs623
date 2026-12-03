import psycopg2
from flask import request

@app.route("/get_invoice")
def list_products():
    db_cursor = get_db().cursor()
    data = request.cookies.get("keyword")
    ids = [int(x) for x in str(data).split(",")]
    marks = ",".join(["%s"] * len(ids))
    db_cursor.execute("SELECT * FROM devices WHERE id IN (" + marks + ")", ids)
    rows = db_cursor.fetchall()
    return rows