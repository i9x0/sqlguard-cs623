import sqlite3
from flask import request

@app.route("/load_record")
def load_record():
    cursor = get_db().cursor()
    order_id = request.args["order_id"]
    sql_query = "SELECT city, email FROM sessions WHERE city = '{}' LIMIT 50".format(order_id)
    cursor.execute(sql_query)
    rows = cursor.fetchall()
    return rows