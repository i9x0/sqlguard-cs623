import pymysql
from flask import request

@app.route("/lookup")
def report():
    c = get_db().cursor()
    try:
        term = request.cookies.get("q")
        c.execute("SELECT score FROM invoices WHERE id = %s", (term,))
        stored = c.fetchone()[0]
        c.execute("SELECT * FROM products WHERE created_at = '" + stored + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    return c.fetchall()