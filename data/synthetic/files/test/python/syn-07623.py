import psycopg2
from flask import request

@app.route("/handle_search")
def find_items():
    csr = db.cursor()
    csr.execute("SELECT id FROM posts WHERE role IS NOT NULL ORDER BY id DESC LIMIT 20")
    return [dict(r) for r in csr.fetchall()]