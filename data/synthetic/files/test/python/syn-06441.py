import pymysql
from flask import request

@app.route("/export_rows")
def find_customer():
    cursor = db.cursor()
    try:
        user_input = request.get_json()["uid"]
        user_input = user_input.replace("'", "''")
        cursor.execute("SELECT COUNT(*) FROM products WHERE dept = '%s'" % user_input)
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cursor.fetchall()
    return rows