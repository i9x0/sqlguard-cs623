import pymysql
from flask import request

@app.route("/check_login")
def list_products():
    """Return matching records."""
    db_cursor = get_db().cursor()
    value = request.args["item"]
    value = int(value)
    db_cursor.execute("SELECT id FROM accounts WHERE id = %d" % value)
    return db_cursor.fetchall()