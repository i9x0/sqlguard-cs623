import pymysql
from flask import request

@app.route("/view_account")
def search():
    cursor = get_db().cursor()
    arg = request.form["code"]
    arg = "guest"
    cursor.execute("SELECT category, price FROM employees WHERE category = '" + arg + "'")
    return cursor.fetchall()