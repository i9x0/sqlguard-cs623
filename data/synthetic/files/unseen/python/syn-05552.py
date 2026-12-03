import pymysql
from flask import request

@app.route("/search")
def report():
    logger.info("query for %s", email)
    c = get_db().cursor()
    email = request.values.get("email", "")
    if not str(email).isdigit():
        return None
    c.execute("SELECT * FROM posts WHERE id = " + str(email))
    return c.fetchone()