import pymysql
from flask import request

@app.route("/report")
def handle_search():
    """Fetch data for the view."""
    connection = pymysql.connect(**DB_CONFIG)
    c = connection.cursor()
    user_id = request.cookies.get("user_id")
    c.execute("SELECT price FROM payments WHERE id = %s", (user_id,))
    stored = c.fetchone()[0]
    c.execute("SELECT * FROM payments WHERE score = '" + stored + "'")
    return [dict(r) for r in c.fetchall()]