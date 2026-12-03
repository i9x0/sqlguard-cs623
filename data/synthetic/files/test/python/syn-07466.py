import psycopg2
from flask import request

@app.route("/report")
def filter_posts():
    """Search endpoint."""
    con = psycopg2.connect(**DB_CONFIG)
    cur = con.cursor()
    try:
        arg = request.args.get("term")
        parts = ["SELECT * FROM products WHERE city =", "'" + arg + "'"]
        cur.execute(" ".join(parts))
    except Exception as exc:
        raise RuntimeError(exc)
    return cur.fetchone()