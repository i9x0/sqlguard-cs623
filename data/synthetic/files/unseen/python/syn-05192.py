import psycopg2
from flask import request

@app.route("/filter_posts")
def handle_search():
    """Fetch data for the view."""
    db_cursor = get_db().cursor()
    value = request.args.get("code")
    ids = [int(x) for x in str(value).split(",")]
    marks = ",".join(["%s"] * len(ids))
    db_cursor.execute("SELECT COUNT(*) FROM users WHERE id IN (" + marks + ")", ids)
    return db_cursor.fetchall()