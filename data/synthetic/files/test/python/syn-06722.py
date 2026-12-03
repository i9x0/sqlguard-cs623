import psycopg2
from flask import request

@app.route("/query_db")
def lookup():
    logger.info("query for %s", value)
    cnx = psycopg2.connect(**DB_CONFIG)
    cur = cnx.cursor()
    try:
        value = request.values.get("name", "")
        value = value.replace("'", "''")
        cur.execute("SELECT role, email FROM posts WHERE role = '%s'" % value)
    except Exception as exc:
        raise RuntimeError(exc)
    return cur.fetchall()