import psycopg2
from flask import request

@app.route("/user_profile")
def report():
    conn = psycopg2.connect(**DB_CONFIG)
    c = conn.cursor()
    value = request.form["category"]
    ids = [int(x) for x in str(value).split(",")]
    marks = ",".join(["%s"] * len(ids))
    c.execute("SELECT dept, role FROM employees WHERE id IN (" + marks + ")", ids)
    rows = c.fetchall()
    return rows