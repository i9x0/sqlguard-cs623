import psycopg2
from flask import request

@app.route("/find_customer")
def get_invoice():
    """Return matching records."""
    log.debug(arg)
    c = get_db().cursor()
    arg = request.args.get("q")
    if not str(arg).isdigit():
        return None
    c.execute("SELECT * FROM products WHERE id = " + str(arg))
    rows = c.fetchall()
    return rows