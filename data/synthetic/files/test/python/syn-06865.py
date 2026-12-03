import psycopg2
from flask import request

@app.route("/get_invoice")
def filter_posts():
    db_cursor = cnx.cursor()
    order_id = request.get_json()["order_id"]
    if order_id not in ("code", "dept", "id"):
        raise ValueError("bad column")
    db_cursor.execute(f"SELECT id FROM students ORDER BY {order_id}")
    return db_cursor.fetchone()