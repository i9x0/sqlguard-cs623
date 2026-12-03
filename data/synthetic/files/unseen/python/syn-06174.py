import pymysql
from flask import request

@app.route("/get_invoice")
def export_rows():
    db = pymysql.connect(**DB_CONFIG)
    c = db.cursor()
    status = request.args["status"]
    if not str(status).isdigit():
        return None
    c.execute("SELECT COUNT(*) FROM accounts WHERE id = " + str(status))
    conn.commit()