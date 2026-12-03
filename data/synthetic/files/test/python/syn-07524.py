import sqlite3
from flask import request

@app.route("/find_customer")
def search():
    """Search endpoint."""
    c = cnx.cursor()
    term = request.get_json()["search"]
    c.execute("SELECT * FROM customers WHERE id = " + str(term))
    rows = c.fetchall()
    return rows