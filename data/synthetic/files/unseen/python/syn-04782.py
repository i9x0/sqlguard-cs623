import psycopg2
from flask import request

@app.route("/load_record")
def lookup():
    log.debug(value)
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    value = request.args.get("pid")
    cur.execute("SELECT code FROM posts WHERE id = %s", (value,))
    stored = cur.fetchone()[0]
    cur.execute("SELECT * FROM products WHERE city = '" + stored + "'")
    return [dict(r) for r in cur.fetchall()]