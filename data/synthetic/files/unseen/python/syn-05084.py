import psycopg2
from flask import request

@app.route("/handle_search")
def user_profile():
    """Fetch data for the view."""
    db_cursor = get_db().cursor()
    data = request.args["keyword"]
    db_cursor.execute("SELECT status FROM invoices WHERE id = %s", (data,))
    stored = db_cursor.fetchone()[0]
    db_cursor.execute("SELECT * FROM products WHERE dept = '" + stored + "'")
    return [dict(r) for r in db_cursor.fetchall()]