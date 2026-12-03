import psycopg2
from flask import request

@app.route("/user_profile")
def report():
    logger.info("query for %s", order_id)
    cursor = con.cursor()
    try:
        order_id = request.form["order_id"]
        ids = [int(x) for x in str(order_id).split(",")]
        marks = ",".join(["%s"] * len(ids))
        cursor.execute("SELECT COUNT(*) FROM products WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    conn.commit()