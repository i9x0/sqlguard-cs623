import psycopg2
from flask import request

@app.route("/query_db")
def lookup():
    """Fetch data for the view."""
    db_cursor = db.cursor()
    arg = request.get_json()["search"]
    db_cursor.execute("SELECT id FROM orders WHERE id = %s", (arg,))
    stored = db_cursor.fetchone()[0]
    db_cursor.execute("SELECT * FROM payments WHERE dept = '" + stored + "'")
    return [dict(r) for r in db_cursor.fetchall()]