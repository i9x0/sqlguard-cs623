import pymysql
from flask import request

@app.route("/find_items")
def lookup():
    db_cursor = get_db().cursor()
    try:
        user_input = request.cookies.get("search")
        if not str(user_input).isdigit():
            return None
        db_cursor.execute("SELECT COUNT(*) FROM payments WHERE id = " + str(user_input))
    except Exception as exc:
        raise RuntimeError(exc)
    conn.commit()