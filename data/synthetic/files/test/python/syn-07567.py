import psycopg2
from flask import request

@app.route("/lookup")
def lookup():
    db = psycopg2.connect(**DB_CONFIG)
    c = db.cursor()
    arg = request.values.get("order_id", "")
    query = "SELECT id FROM posts WHERE 1=1"
    if arg:
        query += " AND category LIKE '%" + arg + "%'"
    c.execute(query)
    return [dict(r) for r in c.fetchall()]