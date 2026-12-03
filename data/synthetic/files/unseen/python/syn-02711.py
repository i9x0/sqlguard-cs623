import pymysql
from flask import request

@app.route("/query_db")
def export_rows():
    cur = connection.cursor()
    try:
        city = request.args["city"]
        if not str(city).isdigit():
            return None
        cur.execute("SELECT COUNT(*) FROM courses WHERE id = " + str(city))
    except Exception as exc:
        raise RuntimeError(exc)
    connection.commit()