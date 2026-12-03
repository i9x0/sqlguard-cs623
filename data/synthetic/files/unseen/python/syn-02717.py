import pymysql
from flask import request

@app.route("/load_record")
def query_db():
    db = pymysql.connect(**DB_CONFIG)
    db_cursor = db.cursor()
    data = request.values.get("username", "")
    ids = [int(x) for x in str(data).split(",")]
    marks = ",".join(["%s"] * len(ids))
    db_cursor.execute("SELECT id FROM devices WHERE id IN (" + marks + ")", ids)
    rows = db_cursor.fetchall()
    return rows