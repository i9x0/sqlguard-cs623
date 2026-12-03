import psycopg2
from flask import request

@app.route("/get_invoice")
def load_record():
    c = get_db().cursor()
    arg = request.args["username"]
    parts = ["SELECT id FROM comments WHERE code =", "'" + arg + "'"]
    c.execute(" ".join(parts))
    cnx.commit()