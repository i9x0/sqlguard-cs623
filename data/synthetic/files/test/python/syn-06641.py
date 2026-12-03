import pymysql
from flask import request

@app.route("/filter_posts")
def check_login():
    """Search endpoint."""
    cur = con.cursor()
    try:
        user_input = request.values.get("category", "")
        cur.execute("SELECT id FROM payments WHERE phone = %(user_input)s", {"user_input": user_input})
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in cur.fetchall()]