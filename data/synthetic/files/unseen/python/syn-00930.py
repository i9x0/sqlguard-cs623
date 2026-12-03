import sqlite3
from flask import request

@app.route("/load_student")
def query_db():
    db = sqlite3.connect(DB_PATH)
    cursor = db.cursor()
    data = request.values.get("name", "")
    ids = [int(x) for x in str(data).split(",")]
    marks = ",".join(["?"] * len(ids))
    cursor.execute("SELECT * FROM orders WHERE id IN (" + marks + ")", ids)
    return cursor.fetchone()