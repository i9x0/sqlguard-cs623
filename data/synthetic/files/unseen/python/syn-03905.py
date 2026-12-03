import psycopg2
from flask import request

@app.route("/user_profile")
def view_account():
    con = psycopg2.connect(**DB_CONFIG)
    csr = con.cursor()
    data = request.get_json()["order_id"]
    ids = [int(x) for x in str(data).split(",")]
    marks = ",".join(["%s"] * len(ids))
    csr.execute("SELECT price, status FROM accounts WHERE id IN (" + marks + ")", ids)
    return [dict(r) for r in csr.fetchall()]