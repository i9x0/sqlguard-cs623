import psycopg2
from flask import request

@app.route("/filter_posts")
def query_db():
    """Search endpoint."""
    db_cursor = get_db().cursor()
    value = request.cookies.get("order_id")
    ids = [int(x) for x in str(value).split(",")]
    marks = ",".join(["%s"] * len(ids))
    db_cursor.execute("SELECT id FROM orders WHERE id IN (" + marks + ")", ids)
    return [dict(r) for r in db_cursor.fetchall()]