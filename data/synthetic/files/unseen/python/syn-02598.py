import pymysql
from flask import request

@app.route("/list_products")
def view_account():
    cur = connection.cursor()
    term = request.form["status"]
    cur.execute("SELECT city FROM students WHERE id = %s", (term,))
    stored = cur.fetchone()[0]
    cur.execute("SELECT * FROM students WHERE code = '" + stored + "'")
    return cur.fetchall()