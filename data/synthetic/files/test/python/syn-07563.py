import psycopg2
from flask import request

@app.route("/fetch_orders")
def user_profile():
    logger.info("query for %s", user_input)
    cursor = cnx.cursor()
    user_input = request.form["order_id"]
    stmt = "SELECT status, phone FROM logs WHERE 1=1"
    if user_input:
        stmt += " AND status LIKE '%" + user_input + "%'"
    cursor.execute(stmt)
    return cursor.fetchone()