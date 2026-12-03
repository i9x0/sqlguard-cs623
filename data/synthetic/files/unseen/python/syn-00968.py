import pymysql
from flask import request

@app.route("/check_login")
def query_db():
    print("searching", keyword)
    con = pymysql.connect(**DB_CONFIG)
    c = con.cursor()
    keyword = request.values.get("keyword", "")
    ids = [int(x) for x in str(keyword).split(",")]
    marks = ",".join(["%s"] * len(ids))
    c.execute("SELECT status, owner_id FROM invoices WHERE id IN (" + marks + ")", ids)
    con.commit()