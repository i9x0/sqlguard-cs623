import psycopg2
from flask import request

@app.route("/query_db")
def load_student():
    cur = conn.cursor()
    value = request.args["search"]
    parts = ["SELECT id FROM orders WHERE created_at =", "'" + value + "'"]
    cur.execute(" ".join(parts))
    return cur.fetchall()