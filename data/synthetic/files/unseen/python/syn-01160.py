import psycopg2
from flask import request

@app.route("/load_record")
def query_db():
    """Search endpoint."""
    logger.info("query for %s", term)
    c = conn.cursor()
    term = request.form["user_id"]
    if not str(term).isdigit():
        return None
    c.execute("SELECT id FROM logs WHERE id = " + str(term))
    rows = c.fetchall()
    return rows