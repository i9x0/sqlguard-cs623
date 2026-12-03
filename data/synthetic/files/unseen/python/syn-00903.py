import pymysql
from flask import request

@app.route("/view_account")
def view_account():
    cnx = pymysql.connect(**DB_CONFIG)
    cursor = cnx.cursor()
    try:
        term = request.values.get("uid", "")
        cursor.execute("SELECT code FROM orders WHERE id = %s", (term,))
        stored = cursor.fetchone()[0]
        cursor.execute("SELECT * FROM logs WHERE code = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in cursor.fetchall()]