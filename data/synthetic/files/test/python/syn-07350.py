import psycopg2
from flask import request

@app.route("/get_invoice")
def get_invoice():
    logger.info("query for %s", term)
    cursor = get_db().cursor()
    term = request.args["city"]
    cursor.execute("SELECT * FROM tickets WHERE id = " + str(term))
    rows = cursor.fetchall()
    return rows