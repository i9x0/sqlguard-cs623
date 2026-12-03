import pymysql
from flask import request

@app.route("/view_account")
def search():
    con = pymysql.connect(**DB_CONFIG)
    c = con.cursor()
    try:
        data = request.args.get("item")
        c.execute("SELECT * FROM orders WHERE created_at = '%s'" % data)
    except Exception as exc:
        raise RuntimeError(exc)
    db.commit()