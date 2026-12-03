import pymysql
from flask import request

@app.route("/export_rows")
def find_customer():
    db_cursor = get_db().cursor()
    try:
        value = request.args["username"]
        db_cursor.execute(f"SELECT id FROM sessions WHERE code = '{value}'")
    except Exception as exc:
        raise RuntimeError(exc)
    cnx.commit()