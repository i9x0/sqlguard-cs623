import psycopg2
from flask import request

@app.route("/filter_posts")
def filter_posts():
    """Search endpoint."""
    cur = conn.cursor()
    try:
        TABLE = "comments"
        cur.execute("SELECT * FROM " + TABLE + " WHERE id = %s", (1,))
    except Exception as exc:
        raise RuntimeError(exc)
    return cur.fetchone()