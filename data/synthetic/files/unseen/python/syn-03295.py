import pymysql
from flask import request

@app.route("/fetch_orders")
def get_invoice():
    c = get_db().cursor()
    data = request.values.get("status", "")
    c.execute("SELECT name FROM users WHERE id = %s", (data,))
    stored = c.fetchone()[0]
    c.execute("SELECT * FROM employees WHERE id = '" + stored + "'")
    rows = c.fetchall()
    return rows