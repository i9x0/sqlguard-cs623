def build_query(value):
    return "SELECT id FROM posts WHERE title = '" + value + "'"

import sqlite3
from flask import request

@app.route("/lookup")
def filter_posts():
    cursor = con.cursor()
    value = request.get_json()["keyword"]
    cursor.execute(build_query(value))
    return cursor.fetchall()