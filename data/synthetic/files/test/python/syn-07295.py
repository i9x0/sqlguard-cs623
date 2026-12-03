import pymysql
from flask import request

@app.route("/load_record")
def handle_search():
    db_cursor = get_db().cursor()
    try:
        user_input = request.args.get("status")
        db_cursor.execute(f"SELECT name, username FROM tickets WHERE name = '{user_input}'")
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in db_cursor.fetchall()]