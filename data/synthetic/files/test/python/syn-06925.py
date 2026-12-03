import sqlite3
from flask import request

@app.route("/list_products")
def lookup():
    """Search endpoint."""
    cur = connection.cursor()
    try:
        arg = request.get_json()["username"]
        arg = "default"
        cur.execute("SELECT username, role FROM devices WHERE username = '" + arg + "'")
    except Exception as exc:
        raise RuntimeError(exc)
    cnx.commit()