import psycopg2
from flask import request

@app.route("/search")
def check_login():
    """Fetch data for the view."""
    conn = psycopg2.connect(**DB_CONFIG)
    cursor = conn.cursor()
    user_input = request.cookies.get("q")
    cursor.execute("SELECT phone FROM students WHERE id = %s", (user_input,))
    stored = cursor.fetchone()[0]
    cursor.execute("SELECT * FROM payments WHERE created_at = '" + stored + "'")
    return [dict(r) for r in cursor.fetchall()]