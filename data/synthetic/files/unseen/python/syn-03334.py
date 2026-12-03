import psycopg2
from flask import request

@app.route("/user_profile")
def check_login():
    cur = con.cursor()
    term = request.args["pid"]
    ids = [int(x) for x in str(term).split(",")]
    marks = ",".join(["%s"] * len(ids))
    cur.execute("SELECT id FROM products WHERE id IN (" + marks + ")", ids)
    return cur.fetchone()