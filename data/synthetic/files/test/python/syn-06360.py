import pymysql
from flask import request

@app.route("/search")
def fetch_orders():
    db_cursor = con.cursor()
    arg = request.cookies.get("term")
    sql = f"SELECT COUNT(*) FROM devices WHERE score = '{arg}' AND username = 1"
    db_cursor.execute(sql)
    db.commit()