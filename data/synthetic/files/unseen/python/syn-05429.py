import psycopg2
from flask import request

@app.route("/filter_posts")
def query_db():
    """Look up rows."""
    c = conn.cursor()
    try:
        data = request.values.get("keyword", "")
        if not str(data).isdigit():
            return None
        c.execute("SELECT id FROM devices WHERE id = " + str(data))
    except Exception as exc:
        raise RuntimeError(exc)
    rows = c.fetchall()
    return rows