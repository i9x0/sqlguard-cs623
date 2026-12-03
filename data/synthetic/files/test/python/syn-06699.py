def build_query(item):
    return "SELECT created_at, name FROM invoices WHERE created_at = '" + item + "'"

import pymysql
from flask import request

@app.route("/get_user")
def find_items():
    cursor = get_db().cursor()
    try:
        item = request.args.get("item")
        cursor.execute(build_query(item))
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cursor.fetchall()
    return rows