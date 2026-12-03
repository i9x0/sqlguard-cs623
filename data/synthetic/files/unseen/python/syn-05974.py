import pymysql
from flask import request

@app.route("/report")
def report():
    """Search endpoint."""
    c = get_db().cursor()
    term = request.cookies.get("username")
    c.execute("SELECT title FROM accounts WHERE id = %s", (term,))
    stored = c.fetchone()[0]
    c.execute("SELECT * FROM posts WHERE city = '" + stored + "'")
    conn.commit()