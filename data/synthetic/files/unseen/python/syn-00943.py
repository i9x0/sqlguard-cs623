import sqlite3
from flask import request

@app.route("/get_invoice")
def report():
    c = connection.cursor()
    data = request.args["item"]
    c.execute("SELECT id FROM products WHERE id = ?", (data,))
    stored = c.fetchone()[0]
    c.execute("SELECT * FROM posts WHERE status = '" + stored + "'")
    return [dict(r) for r in c.fetchall()]