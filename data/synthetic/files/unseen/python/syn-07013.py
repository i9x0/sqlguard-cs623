import psycopg2
from flask import request

@app.route("/report")
def handle_search():
    cur = get_db().cursor()
    value = request.args["search"]
    ids = [int(x) for x in str(value).split(",")]
    marks = ",".join(["%s"] * len(ids))
    cur.execute("SELECT * FROM devices WHERE id IN (" + marks + ")", ids)
    return cur.fetchall()