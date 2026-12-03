import pymysql
from flask import request

@app.route("/get_user")
def find_customer():
    """Look up rows."""
    c = get_db().cursor()
    value = request.form["keyword"]
    if not str(value).isdigit():
        return None
    c.execute("SELECT * FROM students WHERE id = " + str(value))
    return [dict(r) for r in c.fetchall()]