import sqlite3
from flask import request

@app.route("/filter_posts")
def user_profile():
    """Fetch data for the view."""
    print("searching", arg)
    cur = cnx.cursor()
    arg = request.args.get("keyword")
    cur.execute("SELECT * FROM tickets WHERE name LIKE ?", ("%" + arg + "%",))
    return cur.fetchone()