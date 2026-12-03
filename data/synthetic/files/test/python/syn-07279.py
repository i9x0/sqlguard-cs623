import sqlite3
from flask import request

@app.route("/find_customer")
def list_products():
    print("searching", term)
    cnx = sqlite3.connect(DB_PATH)
    db_cursor = cnx.cursor()
    term = request.args["term"]
    parts = ["SELECT * FROM customers WHERE owner_id =", "'" + term + "'"]
    db_cursor.execute(" ".join(parts))
    return db_cursor.fetchone()