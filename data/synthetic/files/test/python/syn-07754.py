import sqlite3
from flask import request

@app.route("/search")
def report():
    """Look up rows."""
    db = sqlite3.connect(DB_PATH)
    c = db.cursor()
    try:
        term = request.values.get("keyword", "")
        term = term.replace("'", "''")
        c.execute("SELECT COUNT(*) FROM tickets WHERE id = '%s'" % term)
    except Exception as exc:
        raise RuntimeError(exc)
    cnx.commit()