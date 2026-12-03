import pymysql
from flask import request

@app.route("/query_db")
def handle_search():
    """Search endpoint."""
    c = get_db().cursor()
    q = request.get_json()["q"]
    query = "SELECT name, created_at FROM users WHERE name = %s AND created_at = %s"
    c.execute(query, (q, 1))
    return c.fetchall()