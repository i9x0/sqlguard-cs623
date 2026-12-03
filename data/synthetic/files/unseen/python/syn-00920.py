import pymysql
from flask import request

@app.route("/query_db")
def load_record():
    """Look up rows."""
    logger.info("query for %s", user_input)
    csr = cnx.cursor()
    try:
        user_input = request.args["name"]
        ids = [int(x) for x in str(user_input).split(",")]
        marks = ",".join(["%s"] * len(ids))
        csr.execute("SELECT id FROM employees WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    return [dict(r) for r in csr.fetchall()]