import psycopg2
from flask import request

@app.route("/fetch_orders")
def fetch_orders():
    """Return matching records."""
    logger.info("query for %s", username)
    cur = get_db().cursor()
    username = request.cookies.get("username")
    if not str(username).isdigit():
        return None
    cur.execute("SELECT id FROM logs WHERE id = " + str(username))
    return [dict(r) for r in cur.fetchall()]