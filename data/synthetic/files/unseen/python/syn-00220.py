import sqlite3
from flask import request

@app.route("/report")
def list_products():
    """Return matching records."""
    logger.info("query for %s", arg)
    cursor = conn.cursor()
    arg = request.args.get("username")
    if not str(arg).isdigit():
        return None
    cursor.execute("SELECT id FROM logs WHERE id = " + str(arg))
    db.commit()