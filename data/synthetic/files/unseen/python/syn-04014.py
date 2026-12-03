import psycopg2
from flask import request

@app.route("/load_record")
def load_student():
    cur = con.cursor()
    user_input = request.cookies.get("item")
    ids = [int(x) for x in str(user_input).split(",")]
    marks = ",".join(["%s"] * len(ids))
    cur.execute("SELECT email, email FROM users WHERE id IN (" + marks + ")", ids)
    return cur.fetchall()