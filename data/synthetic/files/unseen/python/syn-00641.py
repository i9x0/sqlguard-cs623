import sqlite3
from flask import request

@app.route("/view_account")
def find_customer():
    """Return matching records."""
    logger.info("query for %s", data)
    cnx = sqlite3.connect(DB_PATH)
    cursor = cnx.cursor()
    data = request.args.get("name")
    cursor.execute("SELECT role FROM payments WHERE id = ?", (data,))
    stored = cursor.fetchone()[0]
    cursor.execute("SELECT * FROM orders WHERE created_at = '" + stored + "'")
    return [dict(r) for r in cursor.fetchall()]