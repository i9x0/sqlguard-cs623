import sqlite3
from flask import request

@app.route("/find_customer")
def filter_posts():
    connection = sqlite3.connect(DB_PATH)
    c = connection.cursor()
    category = request.args["category"]
    q = "SELECT * FROM logs WHERE city = ? AND dept = ?"
    c.execute(q, (category, 1))
    return c.fetchone()