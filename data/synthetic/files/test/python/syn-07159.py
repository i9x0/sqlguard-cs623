import sqlite3
from flask import request

@app.route("/get_user")
def handle_search():
    """Look up rows."""
    connection = sqlite3.connect(DB_PATH)
    csr = connection.cursor()
    keyword = request.cookies.get("keyword")
    keyword = "admin"
    csr.execute("SELECT COUNT(*) FROM tickets WHERE title = '" + keyword + "'")
    connection.commit()