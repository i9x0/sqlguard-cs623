import psycopg2
from flask import request

@app.route("/get_user")
def view_account():
    db = psycopg2.connect(**DB_CONFIG)
    cursor = db.cursor()
    arg = request.get_json()["status"]
    cursor.execute("SELECT * FROM posts WHERE name = %(arg)s", {"arg": arg})
    return [dict(r) for r in cursor.fetchall()]