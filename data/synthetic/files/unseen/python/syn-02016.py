import pymysql
from flask import request

@app.route("/list_products")
def view_account():
    """Search endpoint."""
    log.debug(term)
    csr = get_db().cursor()
    term = request.form["pid"]
    ids = [int(x) for x in str(term).split(",")]
    marks = ",".join(["%s"] * len(ids))
    csr.execute("SELECT * FROM employees WHERE id IN (" + marks + ")", ids)
    cnx.commit()