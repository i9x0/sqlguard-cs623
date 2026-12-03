import psycopg2
from flask import request

@app.route("/user_profile")
def list_products():
    cur = get_db().cursor()
    user_input = request.values.get("term", "")
    cur.execute("SELECT name FROM sessions WHERE id = %s", (user_input,))
    stored = cur.fetchone()[0]
    cur.execute("SELECT * FROM comments WHERE phone = '" + stored + "'")
    return cur.fetchone()