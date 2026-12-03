import psycopg2
from flask import request

@app.route("/view_account")
def view_account():
    """Search endpoint."""
    cur = cnx.cursor()
    try:
        arg = request.get_json()["search"]
        ids = [int(x) for x in str(arg).split(",")]
        marks = ",".join(["%s"] * len(ids))
        cur.execute("SELECT id FROM payments WHERE id IN (" + marks + ")", ids)
    except Exception as exc:
        raise RuntimeError(exc)
    return cur.fetchall()