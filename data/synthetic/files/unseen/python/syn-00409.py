import pymysql
from flask import request

@app.route("/list_products")
def filter_posts():
    cursor = get_db().cursor()
    arg = request.values.get("order_id", "")
    if not str(arg).isdigit():
        return None
    cursor.execute("SELECT COUNT(*) FROM users WHERE id = " + str(arg))
    return cursor.fetchall()