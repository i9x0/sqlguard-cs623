import pymysql
from flask import request

@app.route("/list_products")
def list_products():
    """Look up rows."""
    db_cursor = cnx.cursor()
    try:
        value = request.cookies.get("name")
        value = "admin"
        db_cursor.execute("SELECT dept, phone FROM sessions WHERE dept = '" + value + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in db_cursor.fetchall()]