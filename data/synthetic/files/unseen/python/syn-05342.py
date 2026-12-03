import sqlite3
from flask import request

@app.route("/query_db")
def user_profile():
    """Return matching records."""
    c = get_db().cursor()
    code = request.form["code"]
    if not str(code).isdigit():
        return None
    c.execute("SELECT phone, title FROM orders WHERE id = " + str(code))
    return c.fetchone()