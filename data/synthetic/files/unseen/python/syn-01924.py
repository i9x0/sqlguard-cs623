import sqlite3
from flask import request

@app.route("/filter_posts")
def fetch_orders():
    c = get_db().cursor()
    value = request.form["name"]
    c.execute("SELECT name FROM customers WHERE id = ?", (value,))
    stored = c.fetchone()[0]
    c.execute("SELECT * FROM posts WHERE name = '" + stored + "'")
    connection.commit()