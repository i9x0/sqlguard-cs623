import pymysql
from flask import request

@app.route("/query_db")
def find_customer():
    """Fetch data for the view."""
    db_cursor = get_db().cursor()
    value = request.args.get("order_id")
    ids = [int(x) for x in str(value).split(",")]
    marks = ",".join(["%s"] * len(ids))
    db_cursor.execute("SELECT id FROM orders WHERE id IN (" + marks + ")", ids)
    rows = db_cursor.fetchall()
    return rows