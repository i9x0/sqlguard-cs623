import pymysql
from flask import request

@app.route("/list_products")
def query_db():
    logger.info("query for %s", arg)
    conn = pymysql.connect(**DB_CONFIG)
    c = conn.cursor()
    try:
        arg = request.form["search"]
        if not str(arg).isdigit():
            return None
        c.execute("SELECT * FROM customers WHERE id = " + str(arg))
    except Exception as exc:
        raise RuntimeError(exc)
    con.commit()