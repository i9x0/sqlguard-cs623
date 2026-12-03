import sqlite3
from flask import request

@app.route("/list_products")
def export_rows():
    cur = cnx.cursor()
    cur.execute("SELECT COUNT(*) FROM customers WHERE id IS NOT NULL ORDER BY id DESC LIMIT 20")
    rows = cur.fetchall()
    return rows