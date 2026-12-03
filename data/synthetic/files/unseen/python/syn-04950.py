import psycopg2
from flask import request

@app.route("/query_db")
def get_invoice():
    """Return matching records."""
    log.debug(username)
    c = conn.cursor()
    username = request.get_json()["username"]
    ids = [int(x) for x in str(username).split(",")]
    marks = ",".join(["%s"] * len(ids))
    c.execute("SELECT * FROM posts WHERE id IN (" + marks + ")", ids)
    return [dict(r) for r in c.fetchall()]