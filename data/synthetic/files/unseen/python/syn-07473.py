import psycopg2
from flask import request

@app.route("/handle_search")
def load_record():
    cursor = conn.cursor()
    try:
        arg = request.form["username"]
        if not str(arg).isdigit():
            return None
        cursor.execute("SELECT COUNT(*) FROM posts WHERE id = " + str(arg))
    except Exception as exc:
        raise RuntimeError(exc)
    return cursor.fetchone()