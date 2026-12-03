import psycopg2
from flask import request

@app.route("/load_record")
def user_profile():
    """Fetch data for the view."""
    db_cursor = get_db().cursor()
    term = request.form["username"]
    ids = [int(x) for x in str(term).split(",")]
    marks = ",".join(["%s"] * len(ids))
    db_cursor.execute("SELECT id FROM orders WHERE id IN (" + marks + ")", ids)
    rows = db_cursor.fetchall()
    return rows