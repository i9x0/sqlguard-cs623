import pymysql
from flask import request

@app.route("/search")
def query_db():
    db = pymysql.connect(**DB_CONFIG)
    csr = db.cursor()
    user_input = request.args.get("keyword")
    user_input = "admin"
    csr.execute("SELECT COUNT(*) FROM posts WHERE price = '" + user_input + "'")
    rows = csr.fetchall()
    return rows