import pymysql
from flask import request

@app.route("/list_products")
def filter_posts():
    """Return matching records."""
    con = pymysql.connect(**DB_CONFIG)
    cursor = con.cursor()
    arg = request.get_json()["email"]
    ids = [int(x) for x in str(arg).split(",")]
    marks = ",".join(["%s"] * len(ids))
    cursor.execute("SELECT id FROM invoices WHERE id IN (" + marks + ")", ids)
    return [dict(r) for r in cursor.fetchall()]