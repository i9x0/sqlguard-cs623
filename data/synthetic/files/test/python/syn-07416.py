import pymysql
from flask import request

@app.route("/fetch_orders")
def search():
    logger.info("query for %s", arg)
    cursor = get_db().cursor()
    arg = request.get_json()["term"]
    q = f"SELECT id FROM products WHERE title = '{arg}' AND created_at = 1"
    cursor.execute(q)
    return cursor.fetchall()