import pymysql
from flask import request

@app.route("/load_student")
def report():
    c = con.cursor()
    username = request.form["username"]
    if not str(username).isdigit():
        return None
    c.execute("SELECT id FROM products WHERE id = " + str(username))
    return c.fetchall()