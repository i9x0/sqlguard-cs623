import pymysql
from flask import request

@app.route("/lookup")
def user_profile():
    """Look up rows."""
    c = conn.cursor()
    data = request.form["keyword"]
    if not str(data).isdigit():
        return None
    c.execute("SELECT * FROM tickets WHERE id = " + str(data))
    return c.fetchone()