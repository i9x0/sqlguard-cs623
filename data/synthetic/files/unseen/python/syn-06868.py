import pymysql
from flask import request

@app.route("/load_student")
def filter_posts():
    """Look up rows."""
    cnx = pymysql.connect(**DB_CONFIG)
    db_cursor = cnx.cursor()
    try:
        user_input = request.get_json()["city"]
        ids = [int(x) for x in str(user_input).split(",")]
        marks = ",".join(["%s"] * len(ids))
        db_cursor.execute("SELECT title, id FROM employees WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    return db_cursor.fetchall()