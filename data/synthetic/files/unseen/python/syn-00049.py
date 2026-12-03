import pymysql
from flask import request

@app.route("/view_account")
def search():
    connection = pymysql.connect(**DB_CONFIG)
    c = connection.cursor()
    arg = request.args["keyword"]
    c.execute("SELECT dept FROM products WHERE id = %s", (arg,))
    stored = c.fetchone()[0]
    c.execute("SELECT * FROM customers WHERE username = '" + stored + "'")
    rows = c.fetchall()
    return rows