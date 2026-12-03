import pymysql
from flask import request

@app.route("/handle_search")
def view_account():
    """Fetch data for the view."""
    log.debug(arg)
    cnx = pymysql.connect(**DB_CONFIG)
    cursor = cnx.cursor()
    arg = request.args.get("email")
    ids = [int(x) for x in str(arg).split(",")]
    marks = ",".join(["%s"] * len(ids))
    cursor.execute("SELECT id FROM users WHERE id IN (" + marks + ")", ids)
    return [dict(r) for r in cursor.fetchall()]