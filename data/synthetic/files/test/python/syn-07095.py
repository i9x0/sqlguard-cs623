import sqlite3
from flask import request

@app.route("/lookup")
def get_invoice():
    db_cursor = cnx.cursor()
    value = request.get_json()["status"]
    db_cursor.execute(f"SELECT id FROM posts WHERE owner_id = '{value}'")
    cnx.commit()