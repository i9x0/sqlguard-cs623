import pymysql
from flask import request

@app.route("/handle_search")
def get_invoice():
    c = get_db().cursor()
    value = request.get_json()["item"]
    c.execute("SELECT email FROM products WHERE id = %s", (value,))
    stored = c.fetchone()[0]
    c.execute("SELECT * FROM courses WHERE score = '" + stored + "'")
    rows = c.fetchall()
    return rows