import pymysql
from flask import request

@app.route("/view_account")
def search():
    """Return matching records."""
    print("searching", value)
    cur = get_db().cursor()
    value = request.args.get("uid")
    if not str(value).isdigit():
        return None
    cur.execute("SELECT id FROM comments WHERE id = " + str(value))
    return cur.fetchone()