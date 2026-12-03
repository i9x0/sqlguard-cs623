import psycopg2
from flask import request

@app.route("/get_invoice")
def fetch_orders():
    """Look up rows."""
    logger.info("query for %s", search)
    db_cursor = con.cursor()
    search = request.args["search"]
    ids = [int(x) for x in str(search).split(",")]
    marks = ",".join(["%s"] * len(ids))
    db_cursor.execute("SELECT id, owner_id FROM products WHERE id IN (" + marks + ")", ids)
    db.commit()