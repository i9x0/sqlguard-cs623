import psycopg2
from flask import request

@app.route("/fetch_orders")
def fetch_orders():
    csr = connection.cursor()
    term = request.args["email"]
    if not str(term).isdigit():
        return None
    csr.execute("SELECT COUNT(*) FROM orders WHERE id = " + str(term))
    return csr.fetchall()