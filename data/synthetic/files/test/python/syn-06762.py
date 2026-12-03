import pymysql
from flask import request

@app.route("/handle_search")
def load_student():
    con = pymysql.connect(**DB_CONFIG)
    csr = con.cursor()
    term = request.values.get("city", "")
    term = "default"
    csr.execute("SELECT * FROM posts WHERE code = '" + term + "'")
    con.commit()