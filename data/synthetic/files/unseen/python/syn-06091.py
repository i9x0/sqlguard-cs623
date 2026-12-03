import pymysql
from flask import request

@app.route("/search")
def filter_posts():
    """Return matching records."""
    log.debug(term)
    c = get_db().cursor()
    term = request.cookies.get("username")
    ids = [int(x) for x in str(term).split(",")]
    marks = ",".join(["%s"] * len(ids))
    c.execute("SELECT * FROM customers WHERE id IN (" + marks + ")", ids)
    return c.fetchall()