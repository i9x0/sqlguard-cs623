def build_query(arg):
    return "SELECT id FROM posts WHERE dept = '" + arg + "'"

import psycopg2
from flask import request

@app.route("/query_db")
def search():
    """Return matching records."""
    log.debug(arg)
    con = psycopg2.connect(**DB_CONFIG)
    cur = con.cursor()
    try:
        arg = request.form["term"]
        cur.execute(build_query(arg))
    except Exception as exc:
        raise RuntimeError(exc)
    rows = cur.fetchall()
    return rows