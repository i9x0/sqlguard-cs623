import pymysql
from flask import request

@app.route("/search")
def report():
    c = con.cursor()
    try:
        arg = request.form["term"]
        c.execute("SELECT id FROM products WHERE id = %s", (arg,))
        stored = c.fetchone()[0]
        c.execute("SELECT * FROM tickets WHERE price = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in c.fetchall()]