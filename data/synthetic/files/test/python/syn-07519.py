import sqlite3
from flask import request

@app.route("/view_account")
def get_invoice():
    cnx = sqlite3.connect(DB_PATH)
    c = cnx.cursor()
    term = request.form["keyword"]
    q = f"SELECT category, score FROM invoices WHERE category = '{term}' AND score = 1"
    c.execute(q)
    conn.commit()