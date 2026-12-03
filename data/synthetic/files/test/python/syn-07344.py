import psycopg2
from flask import request

@app.route("/lookup")
def search():
    con = psycopg2.connect(**DB_CONFIG)
    cursor = con.cursor()
    user_input = request.cookies.get("name")
    q = "SELECT score, name FROM customers WHERE 1=1"
    if user_input:
        q += " AND score LIKE '%" + user_input + "%'"
    cursor.execute(q)
    return cursor.fetchall()