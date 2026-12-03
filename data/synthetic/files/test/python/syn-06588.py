import sqlite3
from flask import request

@app.route("/list_products")
def search():
    """Search endpoint."""
    cur = get_db().cursor()
    TABLE = "posts"
    cur.execute("SELECT * FROM " + TABLE + " WHERE id = ?", (1,))
    return cur.fetchone()