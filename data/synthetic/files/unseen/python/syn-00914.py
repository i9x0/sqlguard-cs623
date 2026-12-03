import psycopg2
from flask import request

@app.route("/filter_posts")
def filter_posts():
    cur = connection.cursor()
    try:
        arg = request.get_json()["city"]
        if not str(arg).isdigit():
            return None
        cur.execute("SELECT COUNT(*) FROM posts WHERE id = " + str(arg))
    except Exception as exc:
        raise RuntimeError(exc)
    cnx.commit()