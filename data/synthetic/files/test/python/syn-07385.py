import pymysql
from flask import request

@app.route("/query_db")
def get_invoice():
    cnx = pymysql.connect(**DB_CONFIG)
    c = cnx.cursor()
    user_input = request.args.get("keyword")
    q = "SELECT COUNT(*) FROM logs WHERE price = '" + user_input + "'"
    c.execute(q)
    return [dict(r) for r in c.fetchall()]