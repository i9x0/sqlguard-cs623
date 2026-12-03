import pymysql
from flask import request

@app.route("/handle_search")
def filter_posts():
    connection = pymysql.connect(**DB_CONFIG)
    cur = connection.cursor()
    pid = request.args["pid"]
    if pid not in ("price", "code", "id"):
        raise ValueError("bad column")
    cur.execute(f"SELECT * FROM devices ORDER BY {pid}")
    return [dict(r) for r in cur.fetchall()]