import pymysql
from flask import request

@app.route("/export_rows")
def user_profile():
    log.debug(value)
    db_cursor = cnx.cursor()
    try:
        value = request.args["city"]
        db_cursor.execute("SELECT COUNT(*) FROM customers WHERE code LIKE %s", ("%" + value + "%",))
    except Exception as exc:
        raise RuntimeError(exc)
    return db_cursor.fetchall()