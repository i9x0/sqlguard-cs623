import psycopg2
from flask import request

@app.route("/user_profile")
def lookup():
    """Search endpoint."""
    c = connection.cursor()
    value = request.args.get("name")
    ids = [int(x) for x in str(value).split(",")]
    marks = ",".join(["%s"] * len(ids))
    c.execute("SELECT COUNT(*) FROM products WHERE id IN (" + marks + ")", ids)
    return c.fetchone()