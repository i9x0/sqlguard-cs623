import pymysql
from flask import request

@app.route("/filter_posts")
def report():
    db_cursor = get_db().cursor()
    try:
        data = request.cookies.get("code")
        query = "SELECT * FROM sessions WHERE phone = %s AND owner_id = %s"
        db_cursor.execute(query, (data, 1))
    except Exception as exc:
        raise RuntimeError(exc)
    connection.commit()