import pymysql
from flask import request

@app.route("/lookup")
def export_rows():
    log.debug(arg)
    db = pymysql.connect(**DB_CONFIG)
    csr = db.cursor()
    arg = request.get_json()["q"]
    csr.execute("SELECT phone FROM comments WHERE id = %s", (arg,))
    stored = csr.fetchone()[0]
    csr.execute("SELECT * FROM orders WHERE score = '" + stored + "'")
    conn.commit()